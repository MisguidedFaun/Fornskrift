// Fornskrift 2.3
// Copyright © 2026 MisguidedFaun. All rights reserved.
// 26 December 2026
//
// The app itself is Fornskrift.html. This program carries it inside, puts it in the user's own
// app data folder and opens it with the user's default browser, so that links in the app stay in
// that browser. Edge and Chrome can show it in a window of its own; other browsers use a tab.
using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;
using Microsoft.Win32;

[assembly: AssemblyTitle("Fornskrift")]
[assembly: AssemblyProduct("Fornskrift")]
[assembly: AssemblyDescription("Fornskrift, made by MisguidedFaun, 26 December 2026")]
[assembly: AssemblyCompany("MisguidedFaun")]
[assembly: AssemblyCopyright("© 2026 MisguidedFaun. All rights reserved.")]
[assembly: AssemblyVersion("2.3.0.0")]

static class Launcher
{
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern int MessageBoxW(IntPtr owner, string text, string title, uint type);

    [DllImport("shlwapi.dll", CharSet = CharSet.Unicode)]
    static extern int AssocQueryStringW(uint flags, int kind, string association, string extra, StringBuilder result, ref uint length);

    static void Main()
    {
        try { Open(Unpack()); }
        catch (Exception e)
        {
            string text = "Fornskrift kunde inte starta. Skicka gärna en bild på den här rutan.\n\n" + e;
            MessageBoxW(IntPtr.Zero, text, "Fornskrift", 0x10010);
        }
    }

    static string Unpack()
    {
        string folder = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "Fornskrift");
        Directory.CreateDirectory(folder);
        string page = Path.Combine(folder, "Fornskrift.html");
        using (Stream source = Assembly.GetExecutingAssembly().GetManifestResourceStream("Fornskrift.html"))
        using (FileStream target = new FileStream(page, FileMode.Create, FileAccess.Write, FileShare.Read))
            source.CopyTo(target);
        return page;
    }

    static void Open(string page)
    {
        // The default browser first; Edge and Chrome only matter if it is unknown or does not start.
        foreach (string exe in new string[] { DefaultBrowser(), Find("msedge.exe"), Find("chrome.exe") })
        {
            if (exe == null) continue;
            try
            {
                string name = Path.GetFileName(exe).ToLowerInvariant(), address = "\"" + new Uri(page).AbsoluteUri + "\"";
                bool window = name == "msedge.exe" || name == "chrome.exe";
                ProcessStartInfo start = new ProcessStartInfo(exe, window ? "--app=" + address + " --window-size=1060,860" : address);
                start.UseShellExecute = false;
                Process.Start(start);
                return;
            }
            catch (Exception) { }   // try the next one
        }
        ProcessStartInfo fallback = new ProcessStartInfo(page);
        fallback.UseShellExecute = true;
        Process.Start(fallback);
    }

    // The program that Windows opens web links with, or null.
    static string DefaultBrowser()
    {
        try
        {
            uint length = 1024;
            StringBuilder path = new StringBuilder((int)length);
            const int Executable = 2;
            if (AssocQueryStringW(0, Executable, "https", "open", path, ref length) != 0) return null;
            return File.Exists(path.ToString()) ? path.ToString() : null;
        }
        catch (Exception) { return null; }
    }

    static string Find(string browser)
    {
        string key = @"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\" + browser;
        foreach (RegistryKey root in new RegistryKey[] { Registry.CurrentUser, Registry.LocalMachine })
            using (RegistryKey k = root.OpenSubKey(key))
            {
                string path = k == null ? null : k.GetValue(null) as string;
                if (path == null) continue;
                path = path.Trim(new char[] { '"' });
                if (File.Exists(path)) return path;
            }
        return null;
    }
}
