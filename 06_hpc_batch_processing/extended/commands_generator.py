#!/usr/bin/python3
# If any issues arise, please contact benjamin.collingwood@ichec.ie

import argparse
import yaml
from pathlib import Path


def parse_yaml_file(path: str):
    config_path = Path(path).resolve()
    with open(config_path, "r") as stream:
        conf = yaml.safe_load(stream)
    return conf


class Jobs:
    def __init__(self, info):
        self.script = info["script"]
        self.parameters = info["parameters"]
        self.job_flags = []
        self.trawl_parameters()

    def str_commands(self):
        out = ""
        for i in self.job_flags:
            out = f"{out}{self.script} {i}\n"
        return out[:-1]  # Removes final \n

    def trawl_parameters(self, curr_flags=[], curr_i=0):
        if curr_i >= len(self.parameters):
            out_str = ""
            for i in curr_flags:
                out_str = f"{out_str}{i} "
            self.job_flags.append(out_str)
            return

        curr_parameter_dict = self.parameters[curr_i]

        if isinstance(curr_parameter_dict, str):
            parameter = curr_parameter_dict
            curr_flags.append(parameter)
            self.trawl_parameters(curr_flags, curr_i + 1)
        else:
            parameter = list(curr_parameter_dict.keys())[0]
            values = curr_parameter_dict[parameter]
            for v in values:
                new_flags = []
                for flag in curr_flags:
                    new_flags.append(flag)
                new_flags.append(parameter)
                new_flags.append(v)
                self.trawl_parameters(new_flags, curr_i + 1)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--config",
        required=True,
        type=Path,
        help="Config file containing the python script and all\
                            the parameters with their values for the jobs.",
    )
    parser.add_argument(
        "--out_file",
        default="commands.txt",
        type=Path,
        help="File to place the commands into.",
    )
    args = parser.parse_args()
    config = args.config

    conf = parse_yaml_file(config)

    all_jobs = Jobs(conf)
    commands = all_jobs.str_commands()
    print(commands)
    out_file = Path(args.out_file).resolve()
    with open(out_file, "w") as outfile:
        print(commands, file=outfile)
