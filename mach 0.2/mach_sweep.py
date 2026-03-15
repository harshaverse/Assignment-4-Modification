import subprocess
import shutil

config_file = "unsteady_CHT_FlatPlate_Conf.cfg"

mach_numbers = [0.02, 0.04, 0.06, 0.08]

for mach in mach_numbers:

    # create a modified config
    new_cfg = f"config_M{mach}.cfg"

    with open(config_file, "r") as f:
        data = f.read()

    data = data.replace("MACH_NUMBER= 0.03059", f"MACH_NUMBER= {mach}")

    with open(new_cfg, "w") as f:
        f.write(data)

    print(f"\nRunning simulation for Mach = {mach}")

    subprocess.run(["SU2_CFD", new_cfg])

    shutil.move("history.csv", f"history_M{mach}.csv")
