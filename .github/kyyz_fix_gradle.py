# Flutter stable minta Gradle & Android Gradle Plugin (AGP) versi baru.
# Project yang di-upload user sering masih pakai versi lama, jadi dipaksa naik di sini.
import os, re, pathlib

GRADLE = "9.3.1"
AGP = "9.1.1"
app = pathlib.Path(os.environ["APP_DIR"], "android")

w = app / "gradle/wrapper/gradle-wrapper.properties"
if w.exists():
    s = w.read_text()
    s = re.sub(r"distributionUrl=.*", f"distributionUrl=https\\\\://services.gradle.org/distributions/gradle-{GRADLE}-all.zip", s)
    w.write_text(s)

agp_plugin = re.compile(r"""(id\(?\s*['"]com\.android\.application['"]\s*\)?\s*version\s*['"])[^'"]+(['"])""")
agp_classpath = re.compile(r"""(com\.android\.tools\.build:gradle:)[^'"]+""")

for rel in ["settings.gradle", "settings.gradle.kts"]:
    f = app / rel
    if f.exists():
        f.write_text(agp_plugin.sub(rf"\g<1>{AGP}\g<2>", f.read_text()))

for rel in ["build.gradle", "build.gradle.kts"]:
    f = app / rel
    if f.exists():
        f.write_text(agp_classpath.sub(rf"\g<1>{AGP}", f.read_text()))

# AGP 9.x baru default ke "new DSL" yang tidak kompatibel dengan gaya lama
# (android {...}, kotlinOptions {...}) yang biasanya ada di project user. Matikan dulu.
gp = app / "gradle.properties"
baris = [l for l in (gp.read_text().splitlines() if gp.exists() else []) if not l.strip().startswith("android.newDsl")]
baris.append("android.newDsl=false")
gp.write_text("\n".join(baris) + "\n")

print(f"Gradle -> {GRADLE}, AGP -> {AGP}, newDsl -> false")
