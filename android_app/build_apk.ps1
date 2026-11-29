$ErrorActionPreference = "Stop"

$Root = "c:\xampp\htdocs\dashboard\Net mirrror\android_app"
$Sdk = "C:\Users\IFFIKIRA\AppData\Local\Android\Sdk"
$BuildTools = "$Sdk\build-tools\34.0.0"
$AndroidJar = "$Sdk\platforms\android-34\android.jar"
$JdkBin = "C:\Program Files\Microsoft\jdk-17.0.21.21-hotspot\bin"

$Aapt2 = "$BuildTools\aapt2.exe"
$D8 = "$BuildTools\d8.bat"
$ZipAlign = "$BuildTools\zipalign.exe"
$ApkSigner = "$BuildTools\apksigner.bat"
$Javac = "$JdkBin\javac.exe"
$Keytool = "$JdkBin\keytool.exe"

$Build = "$Root\build"
if (Test-Path $Build) { Remove-Item -Recurse -Force $Build }
New-Item -ItemType Directory -Force -Path "$Build\gen", "$Build\classes", "$Build\dex" | Out-Null

Write-Host "[1/6] Compiling resources with aapt2..."
& $Aapt2 compile --dir "$Root\app\src\main\res" -o "$Build\compiled_res.zip"
if ($LASTEXITCODE -ne 0) { throw "aapt2 compile failed" }

Write-Host "[2/6] Linking APK and R.java..."
& $Aapt2 link `
    -o "$Build\res_linked.apk" `
    -I $AndroidJar `
    --manifest "$Root\app\src\main\AndroidManifest.xml" `
    "$Build\compiled_res.zip" `
    -A "$Root\app\src\main\assets" `
    --java "$Build\gen" `
    --auto-add-overlay
if ($LASTEXITCODE -ne 0) { throw "aapt2 link failed" }

Write-Host "[3/6] Compiling Java sources..."
$JavaFiles = @()
$JavaFiles += (Get-ChildItem -Recurse -Filter "*.java" "$Build\gen").FullName
$JavaFiles += (Get-ChildItem -Recurse -Filter "*.java" "$Root\app\src\main\java").FullName
& $Javac --release 8 -encoding UTF-8 -classpath $AndroidJar -d "$Build\classes" @JavaFiles
if ($LASTEXITCODE -ne 0) { throw "javac failed" }

Write-Host "[4/6] Dexing classes with d8..."
$ClassFiles = (Get-ChildItem -Recurse -Filter "*.class" "$Build\classes").FullName
& $D8 --min-api 24 --lib $AndroidJar --output "$Build\dex" @ClassFiles
if ($LASTEXITCODE -ne 0) { throw "d8 failed" }

Write-Host "[5/6] Adding classes.dex and aligning APK..."
python -c "
import zipfile
src = r'$Build\res_linked.apk'
dst = r'$Build\unaligned.apk'
dex = r'$Build\dex\classes.dex'
with zipfile.ZipFile(src, 'r') as zin, zipfile.ZipFile(dst, 'w') as zout:
    for info in zin.infolist():
        data = zin.read(info.filename)
        zout.writestr(info, data)
    zout.write(dex, 'classes.dex', compress_type=zipfile.ZIP_DEFLATED)
"
if ($LASTEXITCODE -ne 0) { throw "dex injection failed" }

& $ZipAlign -f -p 4 "$Build\unaligned.apk" "$Build\aligned.apk"
if ($LASTEXITCODE -ne 0) { throw "zipalign failed" }

$Keystore = "$Root\playme-release.keystore"
if (-not (Test-Path $Keystore)) {
    Write-Host "Creating Playme signing keystore..."
    & $Keytool -genkeypair -v -keystore $Keystore -alias playme -keyalg RSA -keysize 2048 -validity 10000 -storepass playme2026 -keypass playme2026 -dname "CN=Playme, OU=Mobile, O=MOHAMMAD FAHAD, L=India, S=India, C=IN"
    if ($LASTEXITCODE -ne 0) { throw "keytool failed" }
}

$OutApk = "c:\xampp\htdocs\dashboard\Net mirrror\Playme.apk"
Write-Host "[6/6] Signing APK -> $OutApk"
& $ApkSigner sign --ks $Keystore --ks-pass pass:playme2026 --key-pass pass:playme2026 --ks-key-alias playme --out $OutApk "$Build\aligned.apk"
if ($LASTEXITCODE -ne 0) { throw "apksigner failed" }

Write-Host "Playme.apk built and signed cleanly: $OutApk"
