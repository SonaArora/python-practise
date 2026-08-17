import free_memory


def test_convert_bytes():
    assert free_memory.convert(1, "bytes") == 1024


def test_convert_kibi():
    assert free_memory.convert(1, "kibi") == 1


def test_convert_mebi():
    assert free_memory.convert(1024, "mebi") == 1


def test_convert_gibi():
    assert free_memory.convert(1048576, "gibi") == 1


def test_convert_tebi():
    assert free_memory.convert(1099511627.776, "tebi") == 1


def test_convert_pebi():
    assert free_memory.convert(1073741824 * 1024, "pebi") == 1


def test_convert_kilo():
    assert free_memory.convert(1, "kilo") == 1


def test_convert_mega():
    assert free_memory.convert(1000, "mega") == 1


def test_convert_giga():
    assert free_memory.convert(1000000, "giga") == 1


def test_convert_tera():
    assert free_memory.convert(1000000000, "tera") == 1


def test_convert_peta():
    assert free_memory.convert(1000000000000, "peta") == 1


def test_parse_info():
    info = free_memory.parse_meminfo("sample_meminfo")
    assert info["MemTotal"] == 1000000
    assert info["MemFree"] == 200000
    assert info["MemAvailable"] == 600000
    assert info["MemUsed"] == info["MemTotal"] - info["MemAvailable"]
    assert info["Shmem"] == 20000
    assert info["buff-cache"] == info["Buffers"] + info["Cached"] + info["SReclaimable"]
    assert info["SwapTotal"] == 500000
    assert info["SwapFree"] == 400000
    assert info["SwapUsed"] == info["SwapTotal"] - info["SwapFree"]
