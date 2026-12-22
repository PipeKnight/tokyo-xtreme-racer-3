"""Run with a C++17 compiler to test the actual patch against synthetic GS records."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
patch, = (root / "patches").glob("*strip-lighting.patch")
endpoint, = (root / "patches").glob("*strip-endpoints.patch")
guard = "\n".join(line[1:] for p in (endpoint, patch)
                  for line in p.read_text().splitlines()
                  if line.startswith("+") and not line.startswith("+++"))
source = r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <vector>
namespace wide { constexpr float original=4.f/3; float ratio=2; float aspect(bool) {return ratio;} }
constexpr int kPrimWords=28;
struct Batch { std::vector<std::uint32_t> prims; };
using Record = std::vector<std::uint32_t>;
void repair(Batch &b, Record &rec, int attr=0x3c, bool g_live=false) {
    const bool fresh_batch=b.prims.empty();
""" + guard + r"""
}
int main() {
    Record a(28), b(28);
    a[12]=a[13]=b[12]=b[13]=b[14]=0x7e100808;
    a[14]=0x68f413ab;
    a[4]=b[6]=11; a[5]=b[7]=19; a[8]=b[8]=13; a[9]=b[9]=21;
    a[15]=b[18]=71; a[17]=b[20]=81; a[21]=b[21]=92; a[23]=b[23]=23;
    a[22]=11; b[22]=12;
    Batch batch;
    repair(batch,b);
    assert(batch.prims.empty());
    batch.prims=a;
    repair(batch,b);
    auto fixed=a;
    fixed[14]=b[14];
    assert(batch.prims==fixed);
    for(int i : {0,1,6,7,8,9,13,18,20,21,23}) {
        auto other=b; other[i]++;
        batch.prims=a;
        repair(batch,other);
        assert(batch.prims==a);
    }
    repair(batch,b,0x3c,true);
    repair(batch,b,0x3d);
    assert(batch.prims==a);
    auto bright=b;
    bright[14]=0x7eff7700;
    repair(batch,bright);
    assert(batch.prims==a);
    batch.prims=fixed;
    repair(batch,bright);
    assert(batch.prims==fixed && bright[14]==0x7eff7700);
    // Takebashi, field 12448. A neutral pass with a corrupt endpoint.
    Record flat=a, second=b;
    flat[12]=flat[13]=second[12]=second[13]=second[14]=0x7e808080;
    flat[14]=0xf63378d1;
    flat[22]=second[22];
    batch.prims=flat;
    repair(batch,second);
    assert(batch.prims[14]==second[14]);
    // Field 12533, the second copy is corrupt across a vertical seam.
    auto previous=a, current=b;
    previous[12]=current[13]=0x7e131211;
    previous[13]=0x7e0f0c0b;
    previous[14]=0x7e000102;
    current[12]=0x7e000000;
    current[14]=0xb59cd080;
    batch.prims=previous;
    repair(batch,current);
    assert(current[14]==previous[14] && batch.prims==previous);
    current[14]=0xb59cd080;
    current[21]++;
    repair(batch,current);
    assert(current[14]==0xb59cd080);
    batch.prims=a;
    wide::ratio=wide::original;
    repair(batch,b);
    assert(batch.prims==a);
}
"""
with tempfile.TemporaryDirectory() as d:
    src = Path(d, "check.cpp")
    src.write_text(source)
    exe = src.with_suffix(".exe")
    subprocess.run([sys.argv[1] if len(sys.argv)>1 else "c++", "-std=c++17",
                    str(src), "-o", str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
