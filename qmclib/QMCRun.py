import os, sys, shutil, json5
from .ductionary import numduct
from .qmclib import *


class QMCRun(numduct):
    __fninfo = "qmcrun.json"
    __fnin = "input.dat"
    __fnout = "output.dat"
    __fnerr = "error.dat"
    __fnslurm = "run.slurm"

    def __init__(
        self,
        params={},
        path=None,
        run_type=None,
        run_cmd=None,
        slurm_header="",
        slurm_extra="",
        slurm_job_name=None,
        slurm_partition="standart",
        slurm_num_nodes=1,
        slurm_num_cpus=8,
        add_files=[],
    ):
        super().__init__()
        self.params = params
        self.path = path
        if run_type != None:
            self.run_type = run_type.lower()
        if run_cmd != None:
            self.run_cmd = (
                run_cmd.replace("$fin", self.__fnin)
                .replace("$fout", self.__fnout)
                .replace("$ferr", self.__fnerr)
            )
        self.slurm_header = slurm_header.strip()
        self.slurm_extra = slurm_extra.strip()
        self.slurm_job_name = slurm_job_name
        self.slurm_partition = slurm_partition
        self.slurm_num_nodes = slurm_num_nodes
        self.slurm_num_cpus = slurm_num_cpus
        self.add_files = add_files

    def make(self):

        slurm_job_details = [
            "#SBATCH --partition=%s" % self.slurm_partition,
            "#SBATCH --ntasks=%d" % (self.slurm_num_nodes * self.slurm_num_cpus),
            "#SBATCH --cpus-per-task=1",
            '#SBATCH --job-name="%s"' % self.slurm_job_name,
        ]

        shutil.rmtree(self.path, ignore_errors=True)
        os.makedirs(self.path)
        write_params(self.path + "/" + self.__fnin, self.params)

        with open(self.path + "/" + self.__fnslurm, "w") as fslurm:
            fslurm.write(self.slurm_header + "\n")
            fslurm.write("\n".join(slurm_job_details) + "\n\n")
            fslurm.write(self.slurm_extra + "\n\n")
            fslurm.write(self.run_cmd + "\n\n")

        for src, tgt in self.add_files:
            if os.path.exists(src) and os.path.getsize(src) > 0:
                shutil.copy2(src, self.path + "/" + tgt)

        self.save_json(self.path + "/" + self.__fninfo, indent=4)

    def load(self, path=None):
        try:
            with open(path + "/" + self.__fninfo, "r") as f:
                self.update(json5.load(f))
        except:
            print('Error: path "%s" cannot be opened!' % path)
            sys.exit(1)
