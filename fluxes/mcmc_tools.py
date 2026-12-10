import os
import sys
import importlib
import numpy as np
from scipy import stats
from scipy.integrate import trapezoid
import corner
from deproject_vis import *
import matplotlib.pyplot as plt

# style setups (always deployed)
_ = importlib.import_module('plot_setups')
plt.style.use(['default', '/home/sandrews/mpl_styles/nice_line.mplstyle'])



""" 
    These autocorrelation tools come directly out of emcee, so I can use them
    after the fact in a reproducible way.
"""
def next_pow_two(n):
    i = 1
    while i < n:
        i = i << 1
    return i

def autocorr_func_1d(x, norm=True):
    x = np.atleast_1d(x)
    if len(x.shape) != 1:
        raise ValueError("invalid dimensions for 1D autocorr function")
    n = next_pow_two(len(x))

    # Compute the FFT and then (from that) the auto-correlation function
    f = np.fft.fft(x - np.mean(x), n=2 * n)
    acf = np.fft.ifft(f * np.conjugate(f))[: len(x)].real
    acf /= 4 * n

    # Optionally normalize
    if norm:
        acf /= acf[0]

    return acf

# Automated windowing procedure following Sokal (1989)
def auto_window(taus, c):
    m = np.arange(len(taus)) < c * taus
    if np.any(m):
        return np.argmin(m)
    return len(taus) - 1

# Following suggestion from Goodman & Weare (2010)
def autocorr_gw2010(y, c=5.0):
    f = autocorr_func_1d(np.mean(y, axis=0))
    taus = 2.0 * np.cumsum(f) - 1.0
    window = auto_window(taus, c)
    return taus[window]

# Following @fardal suggestion on emcee github
def autocorr_new(y, c=5.0):
    f = np.zeros(y.shape[1])
    for yy in y:
        f += autocorr_func_1d(yy)
    f /= len(y)
    taus = 2.0 * np.cumsum(f) - 1.0
    window = auto_window(taus, c)
    return taus[window]


def mcmc_out(samples, logposts, 
             maxtau=1500, cutfactor=50, burnfactor=10, thinfactor=1,
             return_more=False, outliers=True):

    # samples shape
    nstep, nwalk, ndim = samples.shape

    # identify outlier walkers (based on lnprob)
    if outliers:
        ncut = round(nstep / cutfactor)
        dev_ = (np.median(logposts[ncut:,:], axis=0) - \
                np.median(logposts[ncut:,:])) / np.std(logposts[ncut:,:])
        out_ix = np.where(np.abs(dev_) >= 2)

        # reduce 
        samples  = np.delete(samples, out_ix, axis=1)
        logposts = np.delete(logposts, out_ix, axis=1)

    # compute autocorrelation times
    tau_ = np.array([autocorr_new(samples[:-1,:,ix].T)
                     for ix in range(samples.shape[-1])])

    # burn and thin
    tau_max = np.min([tau_.max(), maxtau])
    print(tau_max, tau_.max(), maxtau)
    nburn = round(burnfactor * tau_max)
    nthin = round(thinfactor * tau_max)
    out_ = samples[nburn::nthin,:,:]
    s = list(out_.shape[1:])
    s[0] = np.prod(out_.shape[:2])
    flat_chain = out_.reshape(s)

    pout_ = logposts[nburn::nthin,:]
    s = list(pout_.shape[1:])
    s[0] = np.prod(pout_.shape)
    flat_posts = pout_.reshape(s)

    if return_more:
        return flat_chain, flat_posts, tau_max
    else:
        return flat_chain


def post_summary(p, prec=0.1, mu='peak', CIlevs=[84.135, 15.865]):

    # calculate percentiles as designated
    CI_p = np.percentile(p, CIlevs)

    # find peak of posterior
    if (mu == 'peak'):
        kde_p = stats.gaussian_kde(p)
        ndisc = np.int(np.round((CI_p[0] - CI_p[1]) / prec))
        x_p = np.linspace(CI_p[1], CI_p[0], ndisc)
        pk_p = x_p[np.argmax(kde_p.evaluate(x_p))]
    else:
        pk_p = np.percentile(p, 50.)

    # return the peak and upper, lower 1-sigma
    return (pk_p, CI_p[0]-pk_p, pk_p-CI_p[1])



def walker_traces(samples, logpost, outfile='out.png', priors=None,
                  plbls=None, punits=None):

    # posterior dimensions
    nstep, nwalk, ndim = samples.shape

    fig, ax = plt.subplots(nrows=ndim + 1, ncols=1, 
                           figsize=(6., 1.6 * (ndim + 1)),
                           constrained_layout=True, sharex=True)

    blob = np.dstack((samples, np.reshape(logpost, (nstep, nwalk, 1))))
    steps = np.arange(nstep)

    if plbls is None:
        plbls = ndim * ['']
    if punits is None:
        punits = ndim * ['']

    for ip in range(ndim + 1):

        # priors if provided
        if priors is not None:
            col = 'xkcd:coral pink'
            ks = [3, 2, 1]
            ka = [0.10, 0.25, 0.40]
            if ip < ndim:
                pri_typ = priors['pri_type'][ip]
                pri_par = priors['pri_pars'][ip]
                if pri_typ == 'uniform':
                    mid = (pri_par[0] + pri_par[1]) / 2
                    for ik in range(len(ks)):
                        dev = ks[ik] * (pri_par[1] - pri_par[0]) / np.sqrt(12)
                        ax[ip].axhspan(mid - dev, mid + dev, 
                                       color=col, alpha=ka[ik])
                        ax[ip].axhline(mid, color=col, linestyle='dashed')
                elif pri_typ == 'normal':
                    for ik in range(len(ks)):
                        ax[ip].axhspan(pri_par[0] - ks[ik] * pri_par[1], 
                                       pri_par[0] + ks[ik] * pri_par[1], 
                                       color=col, alpha=ka[ik])
                        ax[ip].axhline(pri_par[0], color=col, 
                                       linestyle='dashed')

        for iw in range(nwalk):
            ax[ip].plot(steps, blob[:,iw,ip], '-k', alpha=0.05)
        ax[ip].plot(steps, np.median(blob[:,:,ip], axis=1), '-', 
                    color='xkcd:bright sky blue', lw=0.5) 

        if ip < ndim:
            pad = (np.max(blob[:,:,ip]) - np.min(blob[:,:,ip])) * 0.05
            ax[ip].set_ylim([np.min(blob[:,:,ip]) - pad,
                             np.max(blob[:,:,ip]) + pad])  
            if punits[ip] == '':
                ax[ip].set_ylabel(plbls[ip])
            else:
                ax[ip].set_ylabel(plbls[ip] + '  (' + punits[ip] + ')')
        else:
            ax[ip].set_ylabel('log(prob)')
            ax[ip].set_xlabel('steps')

    ax[-1].set_ylim([np.min(np.percentile(logpost, 0.5, axis=0)),
                     np.max(logpost)])

    fig.savefig(outfile)
    fig.clf()

    return



def corner_plot(chain, outfile='out.png', 
                plbls=None, punits=None, priors=None):

    nsamples, ndim = chain.shape

    if plbls is None:
        plbls = ndim * ['']
    if punits is None:
        punits = ndim * ['']
    plabels = []
    for ip in range(ndim):
        if punits[ip] == '':
            plabels += [plbls[ip]]
        else:
            plabels += [plbls[ip] + '  (' + punits[ip] + ')']

    c_rng = []
    for ip in range(ndim):
        pad = (chain[:,ip].max() - chain[:,ip].min()) * 0.1
        c_rng += [[chain[:,ip].min() - pad, chain[:,ip].max() + pad]]
    c_bin = 20

    fig, axs = plt.subplots(ndim, ndim, 
                            figsize=(2.0 * ndim + 0.5, 2.0 * ndim))

    corner.corner(chain, levels=(1-np.exp(-0.5*(np.array([1, 2, 3]))**2)),
                  bins=c_bin, range=c_rng, fig=fig, labels=plabels)

    if priors is not None:

        for ip in range(ndim):
            pt = priors['pri_type'][ip]
            pp = priors['pri_pars'][ip]
            x = np.linspace(c_rng[ip][0], c_rng[ip][1], c_bin + 1)

            if pt == 'uniform':
                px = np.abs(np.diff(x)[0]) * np.full(c_bin + 1, nsamples) / \
                     np.diff(pp)
                px[np.logical_or((x >= pp[1]), (x <= pp[0]))] = 0.
                axs[ip][ip].step(x, px, '-', color='xkcd:coral pink', zorder=0,
                                 where='post')

            elif pt == 'normal':
                px = np.exp(-0.5 * (x - pp[0])**2 / pp[1]**2) / \
                     np.sqrt(2 * np.pi * pp[1]**2)
                px *= np.abs(np.diff(x)[0]) * nsamples
                axs[ip][ip].step(x, px, color='xkcd:coral pink', zorder=0,
                                 where='post')

            elif pt == 'normuni':
                px = np.where(x > pp[1], 0,
                              np.where(x < 0, np.exp(-(x / pp[0])**2 / 2), 1))
                px /= (pp[1] + pp[0] * np.sqrt(np.pi / 2))
                px *= np.abs(np.diff(x)[0]) * nsamples
                axs[ip][ip].step(x, px, color='xkcd:coral pink', zorder=0,
                                 where='post')
    

    plt.savefig(outfile)
    fig.clf()
 
    return



def vis_profile_posteriors(visdata, chain, incl=0, PA=0, duv=1, Ndraws=100,
                           model_type='point', outfile='out.png'):

    # parse input data
    u, v, nu, vis, wgt = visdata
    uvdist = np.sqrt(u**2 + v**2) / 1e3

    class Visibility:
        def __init__(self, vis, u, v, wgt):
            self.vis = vis
            self.u = u
            self.v = v
            self.wgt = wgt

    dvis = Visibility(vis, u, v, wgt)


    # define uvbins
    uvbins = np.arange(0, uvdist.max(), duv)


    # binned deprojected visibility profile
    _offx = np.median(chain, axis=0)[-2]
    _offy = np.median(chain, axis=0)[-1]
    vp = deproject_vis(dvis, uvbins, incl=incl, PA=PA, offx=_offx, offy=_offy)

    # unbinned deprojected visibilities
    vp_ = deproject_vis(dvis, incl=incl, PA=PA, offx=_offx, offy=_offy)


    # visibility model
    if model_type == 'point':
        def vis_model(pars, u, v, nu):
            # define the model fixed at the phase center
            mvis = pars[0] * np.ones_like(u) + 1j*np.zeros_like(u)

            # phase shift to treat the offsets
            scl = np.pi / (180 * 3600)
            dx, dy = -pars[1] * scl, -pars[2] * scl
            phase_shift = np.exp(-2 * np.pi * 1j*(u * dx + v * dy))
            mvis *= phase_shift

            return mvis



    # visibility profile + posterior draws
    fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(5.5, 7.5),
                           constrained_layout=True,
                           gridspec_kw={'height_ratios':[1, 1],
                                        'hspace':0.10})


    # calculate the appropriate rescaling factor for the weights
    devs_imag = vp_.vis_prof.imag * np.sqrt(wgt)
    print(f'\n        std dev of imaginaries: {np.std(devs_imag):.2f}')
    print(f'        weight re-scaling factor: {1./np.std(devs_imag)**2:.2f}')
    print('\n')


    rix = np.random.randint(0, chain.shape[0], Ndraws)
    for j in range(Ndraws):

        mdraw = vis_model(chain[rix[j],:], u, v, nu)

        mvp = deproject_vis(Visibility(mdraw, u, v, wgt), uvbins,
                            incl=incl, PA=PA, offx=_offx, offy=_offy)

        ax[0].plot(1e-3 * mvp.rho_uv, mvp.vis_prof.real,
                   'xkcd:fuchsia', alpha=0.05, rasterized=True)

        ax[1].plot(1e-3 * mvp.rho_uv, mvp.vis_prof.imag,
                   'xkcd:fuchsia', alpha=0.05, rasterized=True)

    ax[0].axhline(y=0, linestyle=':', color='darkslategray')
    ax[0].errorbar(1e-3 * vp.rho_uv, vp.vis_prof.real,
                   yerr=vp.err_std.real, fmt='o', color='k', ms=4,
                   zorder=0, alpha=0.5, rasterized=True)

    ax[0].set_xlim([0, 1.2 * 1e-3 * mvp.rho_uv.max()])
    ax[0].set_ylim([-1.5 * np.percentile(vp.vis_prof.real, 95),
                    1.5 * np.percentile(vp.vis_prof.real, 95)])
    ax[0].set_ylabel('real visibilities (Jy)')
    ax[0].set_xlabel('deprojected baseline length (k$\lambda$)')

    ax[1].axhline(y=0, linestyle=':', color='darkslategray')
    ax[1].errorbar(1e-3 * vp.rho_uv, vp.vis_prof.imag,
                   yerr=vp.err_std.real, fmt='o', color='k', ms=4,
                   zorder=0, alpha=0.5, rasterized=True)
    ax[1].set_xlim([0, 1.2 * 1e-3 * mvp.rho_uv.max()])
    ax[1].set_ylim([-1.5 * np.percentile(vp.vis_prof.real, 95),
                     1.5 * np.percentile(vp.vis_prof.real, 95)])
    ax[1].set_ylabel('imag visibilities (Jy)')
    ax[1].set_xlabel('deprojected baseline length (k$\lambda$)')

    fig.savefig(outfile)
    fig.clf()

    return
