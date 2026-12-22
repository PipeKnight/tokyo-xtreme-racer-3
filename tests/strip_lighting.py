"""Run with a C++17 compiler to test the actual patch against synthetic GS records."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
patch, = (root / "patches").glob("*strip-lighting.patch")
endpoint, = (root / "patches").glob("*strip-endpoints.patch")
fallback, = (root / "patches").glob("*strip-fallback.patch")
guard = "\n".join(line[1:] for p in (endpoint, patch, fallback)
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
    // Takebashi field 13941. No matching edge in this batch.
    Record lone(28);
    lone[12]=0x7e141212; lone[13]=0x7e0f0c0b; lone[14]=0x82fc3bfc;
    Batch empty;
    auto clipped=lone;
    repair(empty,clipped);
    assert(clipped[14]==lone[13] && empty.prims.empty());
    for (int i=0; i<7; ++i) {
        auto test=lone;
        if (i==0) test[1]=1;
        if (i==1) test[12]=0x7e002900;
        if (i==2) test[13]=0x7f000000;
        if (i==3) test[14]=0x7eff7700;
        if (i==4) test[14]=0x805f3000;
        const auto before=test;
        repair(empty,test,i==5?0x3d:0x3c,i==6);
        assert(test==before);
    }
    wide::ratio=wide::original;
    const auto untouched=lone;
    repair(empty,lone);
    assert(lone==untouched);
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
