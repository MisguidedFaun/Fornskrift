// Fornskrift 2.2
// Copyright © 2026 MisguidedFaun. All rights reserved.
// 26 December 2026
//
// The app itself is Fornskrift.html. This program carries it inside, puts it in the user's own
// app data folder and opens it in a window of its own with Edge (or Chrome). If neither is
// installed, it opens in the default browser.
using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using Microsoft.Win32;

[assembly: AssemblyTitle("Fornskrift")]
[assembly: AssemblyProduct("Fornskrift")]
[assembly: AssemblyDescription("Fornskrift, made by MisguidedFaun, 26 December 2026")]
[assembly: AssemblyCompany("MisguidedFaun")]
[assembly: AssemblyCopyright("© 2026 MisguidedFaun. All rights reserved.")]
[assembly: AssemblyVersion("2.2.0.0")]

static class Launcher
{
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern int MessageBoxW(IntPtr owner, string text, string title, uint type);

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
        foreach (string browser in new string[] { "msedge.exe", "chrome.exe" })
        {
            string exe = Find(browser);
            if (exe == null) continue;
            try
            {
                ProcessStartInfo start = new ProcessStartInfo(exe, "--app=\"" + new Uri(page).AbsoluteUri + "\" --window-size=1060,860");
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
