def get_vals(dict, keys):
    return tuple([dict[key] for key in keys])


def write_params(fn, params):
    with open(fn, "w") as f:
        f.write("'%s'\n" % params["title"])
        f.write("%d\n" % params["irn"])
        f.write(
            "%d %d '%s'\n"
            % get_vals(params, ["iperiodic", "ibasis", "which_analytical_basis"])
        )
        f.write("%g %g '%s'\n" % get_vals(params, ["hb", "etrial", "eunit"]))
        f.write(
            "%d %d %d %d %d\n"
            % get_vals(params, ["nstep", "nblk", "nblkeq", "nconf", "nconf_new"])
        )
        f.write("%d %d %d %d\n" % get_vals(params, ["idump", "irstar", "isite", "ipr"]))
        f.write(
            "%d %g %g %g %g\n"
            % get_vals(params, ["imetro", "delta", "deltar", "deltat", "fbias"])
        )
        f.write(
            "%d %d %d %d %d %d %d %d %d\n"
            % get_vals(
                params,
                [
                    "idmc",
                    "ipq",
                    "itau_eff",
                    "iacc_rej",
                    "icross",
                    "icuspg",
                    "idiv_v",
                    "icut_br",
                    "icut_e",
                ],
            )
        )
        f.write("%d %g\n" % get_vals(params, ["nfprod", "tau"]))
        f.write("%d %d %d %d\n" % get_vals(params, ["nloc", "numr", "nforce", "nefp"]))
        if params["nloc"] == -7:
            f.write(
                "%15.8f %15.8f %15.8f\n"
                % get_vals(params, ["gndot_v0", "gndot_rho", "gndot_s"])
            )
        if params["nloc"] == -8:
            f.write(
                "%d %d %15.8f %15.8f %d\n"
                % get_vals(
                    params, ["gs_ndim", "gs_npot", "gs_scale", "gs_vb", "hsf_nf"]
                )
            )
            for i in range(params["gs_npot"]):
                f.write("%d " % params["gs_ncent"][i])
            f.write("\n")
            for i in range(params["gs_npot"]):
                f.write(
                    "%15.8f %15.8f %15.8f\n"
                    % (params["gs_v0"][i], params["gs_rho"][i], params["gs_s"][i])
                )
                for j in range(params["gs_ncent"][i]):
                    for k in range(params["gs_ndim"]):
                        f.write("%15.8f " % params["gs_cent"][i][j][k])
                    f.write("\n")
            for i in range(params["hsf_nf"]):
                f.write("%d %15.8f\n" % (params["hsf_type"][i], params["hsf_c"][i]))
                if params["hsf_type"][i] == 1:
                    for j in range(params["gs_ndim"] - 1):
                        f.write("%15.8f " % params["hsf_gargs"][i][j])
                elif params["hsf_type"][i] == 2:
                    f.write("%15.8f " % params["hsf_gargs"][i][0])
                for j in range(params["gs_ndim"]):
                    f.write("%15.8f " % params["hsf_cent"][i][j])
                f.write("\n")

        f.write("%d %d\n" % get_vals(params, ["nelec", "nup"]))

        f.write("\n'--- Geometry section ---'\n")
        f.write("%d\n" % params["ndim"])
        f.write("%d %d\n" % get_vals(params, ["nctype", "ncent"]))
        for iwctype in params["iwctype"]:
            f.write("%d " % iwctype)
        f.write("\n")
        for znuc in params["znuc"]:
            f.write("%25.12f " % znuc)
        f.write("\n")
        for cent in params["cent"]:
            for e in cent:
                f.write("%25.12f " % e)
            f.write("\n")

        f.write("\n'--- Determinantal section ---'\n")
        f.write("%d\n" % params["inum_orb"])
        f.write("%d %d %d\n" % get_vals(params, ["ndet", "nbasis", "norb"]))
        for n in range(params["ndim"]):
            for cent in params["floating_gauss_cent"]:
                f.write("%25.12f " % cent[n])
            f.write("\n")
        for width in params["floating_gauss_width"]:
            f.write("%25.12f " % width)
        f.write("\n")
        for n in range(params["ndet"]):
            for iworbd in params["iworbd"][n]:
                f.write("%d " % iworbd)
            f.write("\n")
        f.write("\n")

        f.write("%d\n" % params["ncsf"])
        for csf_coef in params["csf_coef"]:
            f.write("%g " % csf_coef)
        f.write("\n")
        for ndet_in_csf in params["ndet_in_csf"]:
            f.write("%d " % ndet_in_csf)
        f.write("\n")
        for iwdet_in_csf, cdet_csf in zip(params["iwdet_in_csf"], params["cdet_csf"]):
            for i in iwdet_in_csf:
                f.write("%d " % i)
            f.write("\n")
            for c in cdet_csf:
                f.write("%g " % c)
            f.write("\n")
        f.write("\n")

        f.write("\n'--- Jastrow section ---'\n")
        f.write("%d\n" % params["ianalyt_lap"])
        f.write(
            "%d %d %d %d %d %d\n"
            % get_vals(params, ["ijas", "isc", "nspin1", "nspin2", "nord", "ifock"])
        )
        f.write("%d %d %d\n" % get_vals(params, ["norda", "nordb", "nordc"]))
        f.write("%g %g\n" % get_vals(params, ["scalek", "a21"]))
        for a in params["a"]:
            for aa in a:
                f.write("%g " % aa)
            f.write("\n")
        for b in params["b"]:
            for bb in b:
                f.write("%g " % bb)
            f.write("\n")
        for c in params["c"]:
            for cc in c:
                f.write("%g " % cc)
            f.write("\n")

        f.write("\n'--- Optional features section ---'\n")
        f.write("&opt_list ")
        f.write("ifixe=%d\n" % params["opt_list"]["ifixe"])
        f.write(
            " " * 10 + "xfix=" + "%g " * 3 % tuple(params["opt_list"]["xfix"]) + "\n"
        )
        f.write(" " * 10 + "iperturb=%d\n" % params["opt_list"]["iperturb"])
        f.write(" " * 10 + "icoosys=%d\n" % params["opt_list"]["icoosys"])
        f.write(" " * 10 + "xmax=%g\n" % params["opt_list"]["xmax"])
        f.write(
            " " * 10
            + "iantiferromagnetic=%d\n" % params["opt_list"]["iantiferromagnetic"]
        )
        f.write(" " * 10 + "izigzag=%d\n" % params["opt_list"]["izigzag"])
        f.write("/\n")

        f.write("\n'--- Optimization section ---'\n")
        f.write(
            "%d %d %g %g %g\n"
            % get_vals(
                params, ["nopt_iter", "nblk_max", "add_diag", "p_var", "tol_energy"]
            )
        )
        f.write(
            "%d %d %d %d %d %d %s %d\n"
            % get_vals(
                params,
                [
                    "NDATA",
                    "NPARM",
                    "icusp",
                    "icusp2",
                    "NSIG",
                    "NCALLS",
                    "iopt",
                    "ipr_opt",
                ],
            )
        )
        f.write(
            "%d %d %d %d\n" % get_vals(params, ["i3body", "irewgt", "iaver", "istrech"])
        )
        f.write(
            "%d "
            * 10
            % get_vals(
                params,
                [
                    "ipos",
                    "idcds",
                    "idcdr",
                    "idcdt",
                    "id2cds",
                    "id2cdr",
                    "id2cdt",
                    "idbds",
                    "idbdr",
                    "idbdt",
                ],
            )
            + "\n"
        )
        for lo in params["lo"]:
            f.write("%d " % lo)
        f.write("\n")
        f.write("%d " % params["nparml"])
        nparm_vals = get_vals(
            params,
            [
                "nparma",
                "nparmb",
                "nparmc",
                "nparmf",
                "nparmcsf",
                "nparms",
                "nparmg",
            ],
        )
        for vals in nparm_vals:
            for val in vals:
                f.write("%d " % val)
        for nparmo in params["nparmo"]:
            f.write("%d " % nparmo)
        f.write("\n")
        for iwo in params["iwo"]:
            for iwoi in iwo:
                f.write("%d " % iwoi)
            f.write("\n")
        for iworb in params["iworb"]:
            f.write("%d " % iworb)
        f.write("\n")
        for iwbase in params["iwbase"]:
            f.write("%d " % iwbase)
        f.write("\n")
        for iwcsf in params["iwcsf"]:
            f.write("%d " % iwcsf)
        f.write("\n")
        for iwjasa in params["iwjasa"]:
            for iwjasaa in iwjasa:
                f.write("%d " % iwjasaa)
            f.write("\n")
        for iwjasb in params["iwjasb"]:
            for iwjasbb in iwjasb:
                f.write("%d " % iwjasbb)
            f.write("\n")
        for iwjasc in params["iwjasc"]:
            for iwjascc in iwjasc:
                f.write("%d " % iwjascc)
            f.write("\n")
        f.write("%d %d\n" % get_vals(params, ["necn", "nebase"]))
        for ieorb in params["ieorb"]:
            f.write("%d " % ieorb)
        f.write("\n")
        for iebase in params["iebase"]:
            f.write("%d " % iebase)
        f.write("\n")
        for ipivot in params["ipivot"]:
            f.write("%d " % ipivot)
        f.write("\n")
        f.write("%g\n" % params["eave"])
        f.write(
            "%g %g %d %d %d\n"
            % get_vals(
                params, ["pmarquardt", "tau_fit", "noutput", "nstep_fit", "ibold"]
            )
        )
        f.write("%s " % ("T" if params["analytic"] else "F"))
        f.write("%s\n" % ("T" if params["cholesky"] else "F"))
        for norb_constraints in params["norb_constraints"]:
            f.write("%d " % norb_constraints)
        f.write("\n")
        for orb_constraints in params["orb_constraints"]:
            for e in orb_constraints:
                f.write("%d " % e)
            f.write("\n")
        f.write("end\nexit\n")
