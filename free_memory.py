import argparse
import sys


def parse_meminfo(filename):

    parameters = [
        "MemTotal",
        "MemFree",
        "MemAvailable",
        "Buffers",
        "Cached",
        "Shmem",
        "SReclaimable",
        "SwapTotal",
        "SwapCached",
        "SwapFree",
    ]
    mem_info = {}
    temp = {}

    try:
        with open(filename, "r") as f:
            for item in f:
                key, value = item.split(":", 1)
                if key in parameters:
                    value = int(value.split()[0])
                    temp[key] = value
                    mem_info[key] = value
            cache = mem_info["Cached"] + mem_info["SReclaimable"]
            mem_info["buff-cache"] = cache + mem_info["Buffers"]
            mem_info["MemUsed"] = mem_info["MemTotal"] - mem_info["MemAvailable"]
            mem_info["SwapUsed"] = mem_info["SwapTotal"] - mem_info["SwapFree"]
    except FileNotFoundError as e:
        print(f"{e}")
        return None
    except PermissionError:
        print(f"Permission denied accessing file {filename}")
        return None
    return mem_info


def convert(value, unit):
    decimal_units = {
        "bytes": 1024,
        "kibi": 1,
        "mebi": 1 / 2**10,
        "gibi": 1 / 2**20,
        "tebi": 1 / 2**30,
        "pebi": 1 / 2**40,
        "kilo": 1 * 1024 / 10**3,
        "mega": 1 * 1024 / 10**6,
        "giga": 1 * 1024 / 10**9,
        "tera": 1 * 1024 / 10**12,
        "peta": 1 * 1024 / 10**15,
    }
    return int(value * decimal_units[unit])


def display(info, unit):
    print(
        f"{'':>10}"
        f"{'total':>10}"
        f"{'used':>10}"
        f"{'free':>10}"
        f"{'shared':>10}"
        f"{'buf/cache':>10}"
        f"{'available':>10}"
    )

    print(
        f"{'Mem:':<10}"
        f"{convert(info['MemTotal'], unit):>10}"
        f"{convert(info['MemUsed'], unit):>10}"
        f"{convert(info['MemFree'], unit):>10}"
        f"{convert(info['Shmem'], unit):>10}"
        f"{convert(info['buff-cache'], unit):>10}"
        f"{convert(info['MemAvailable'], unit):>10}"
    )
    print(
        f"{'Swap:':<10}{convert(info['SwapTotal'], unit):>10}"
        f"{convert(info['SwapUsed'], unit):>10}"
        f"{convert(info['SwapFree'], unit):>10}"
    )


if __name__ == "__main__":
    mem_info = parse_meminfo("/proc/meminfo")
    if mem_info is None:
        sys.exit()

    parser = argparse.ArgumentParser(
        description="Display Linux memory and swap information"
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-b", "--bytes", action="store_const", const="bytes")
    group.add_argument("-m", "--mebi", action="store_const", const="mebi")
    group.add_argument("-k", "--kibi", action="store_const", const="kibi")
    group.add_argument("-g", "--gibi", action="store_const", const="gibi")
    group.add_argument("--tebi", action="store_const", const="tebi")
    group.add_argument("--pebi", action="store_const", const="pebi")
    group.add_argument("--mega", action="store_const", const="mega")
    group.add_argument("--kilo", action="store_const", const="kilo")
    group.add_argument("--giga", action="store_const", const="giga")
    group.add_argument("--tera", action="store_const", const="tera")
    group.add_argument("--peta", action="store_const", const="peta")
    args = parser.parse_args()

    units = {
        "bytes": args.bytes,
        "kibi": args.kibi,
        "mebi": args.mebi,
        "gibi": args.gibi,
        "tebi": args.tebi,
        "pebi": args.pebi,
        "mega": args.mega,
        "kilo": args.kilo,
        "giga": args.giga,
        "tera": args.tera,
        "peta": args.peta,
    }

    selected_unit = next((name for name, selected in units.items() if selected), "kibi")
    display(mem_info, selected_unit)
