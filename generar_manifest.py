from pathlib import Path

IPA_URL = "https://hholazdzd.github.io/Sego_hub-IOS/Sego_2017-signed.ipa"
MANIFEST_URL = "https://hholazdzd.github.io/Sego_hub-IOS/manifest.plist"
BUNDLE_ID = "com.sego2017.hubios"
BUNDLE_VERSION = "1.0.0"
APP_TITLE = "Sego_2017"

plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>items</key>
  <array>
    <dict>
      <key>assets</key>
      <array>
        <dict>
          <key>kind</key>
          <string>software-package</string>
          <key>url</key>
          <string>{IPA_URL}</string>
        </dict>
      </array>
      <key>metadata</key>
      <dict>
        <key>bundle-identifier</key>
        <string>{BUNDLE_ID}</string>
        <key>bundle-version</key>
        <string>{BUNDLE_VERSION}</string>
        <key>kind</key>
        <string>software</string>
        <key>title</key>
        <string>{APP_TITLE}</string>
      </dict>
    </dict>
  </array>
</dict>
</plist>
"""

Path("manifest.plist").write_text(plist_content.strip() + "\n", encoding="utf-8")
install_link = f"itms-services://?action=download-manifest&url={MANIFEST_URL}"

print("Archivo manifest.plist creado correctamente.")
print("Enlace para Safari del iPad:")
print(install_link)
