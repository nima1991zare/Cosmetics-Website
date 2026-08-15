' ============================================================
' FAMA — راه‌انداز فروشگاه (اجرای محلی بدون پنجره کنسول)
' Launches a local web server (hidden) and opens the site.
' ============================================================
Option Explicit

Dim shell, fso, sitePath, url
Set shell = CreateObject("WScript.Shell")
Set fso   = CreateObject("Scripting.FileSystemObject")

sitePath = fso.GetParentFolderName(WScript.ScriptFullName)
url = "http://localhost:8734/index.html"

' Start the local server with a hidden window.
' If a server is already running on this port, the new one exits silently.
shell.CurrentDirectory = sitePath
shell.Run "cmd /c python -m http.server 8734 --bind 127.0.0.1", 0, False

' Give the server a moment to start, then open the default browser.
WScript.Sleep 900
shell.Run url
