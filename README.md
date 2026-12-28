<p align="center"><img src="img/berwin.svg" width="100%" alt="BERWIN, a short night drive animation"></p>

<h3 align="center">Hi, I'm Martin. I make apps for phones and computers, and watch faces for Garmin.</h3>

```rust
use std::fmt;

struct Berwin {
    username: &'static str,
    name: &'static str,
    code: Vec<(&'static str, Vec<&'static str>)>,
    gaming: Vec<&'static str>,
}

impl Berwin {
    fn new() -> Self {
        Self {
            username: "TheBerwin",
            name: "Martin Filip",
            code: vec![
                ("mobile", vec!["Flutter", "Dart", "Swift", "Java"]),
                ("desktop", vec!["Flutter", "Electron", "SwiftUI", "Python"]),
                ("web", vec!["JavaScript", "PHP", "HTML5", "CSS3"]),
                ("browser", vec!["Tampermonkey", "CesiumJS"]),
                ("embedded", vec!["C", "Monkey C", "Garmin Connect IQ"]),
                ("scripting", vec!["Python", "PowerShell", "Shell"]),
                ("hardware", vec!["FPV", "Analog cameras", "3D printing"]),
                ("modeling", vec!["Fusion 360", "Blender"]),
                ("design", vec!["Photoshop", "DaVinci Resolve", "Topaz AI"]),
                ("tools", vec!["VS Code", "GitHub Actions"]),
            ],
            gaming: vec![
                "Escape from Tarkov",
                "Fragmentary Order",
                "Bodycam",
                "GTA IV",
                "GTA VI",
            ],
        }
    }
}

impl fmt::Display for Berwin {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        writeln!(f, "{} ({})", self.name, self.username)?;

        writeln!(f, "\nCode:")?;
        for (category, items) in &self.code {
            writeln!(f, "  {}: {}", category, items.join(", "))?;
        }

        writeln!(f, "\nGaming:")?;
        for game in &self.gaming {
            writeln!(f, "  - {game}")?;
        }
        Ok(())
    }
}

fn main() {
    let me = Berwin::new();
    println!("{me}");
}
```

## Projects

<!-- One animated scene, every link shows its part of img/projects.svg. Keep it on one line, a space would leave a gap. gap.svg fills the last 6 px so the seams stay on whole pixels. -->
<p align="center"><a href="https://github.com/TheBerwin/M-POWERPLAY-FX"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#m-powerplay-fx"><img src="img/projects.svg#m-powerplay-fx" align="top" alt="M-POWERPLAY-FX: Live effects, film looks, frames and titles for analog cameras. Runs on ImmersionRC PowerPlay."></picture></a><a href="https://github.com/TheBerwin/MLAB"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#mlab"><img src="img/projects.svg#mlab" align="top" alt="MLAB: Dithering, analog film, infrared and film looks for photos and videos. Runs on iPhone, Android, macOS, Windows."></picture></a><picture><source media="(max-width: 1300px)" srcset="img/none.svg"><img src="img/gap.svg" align="top" alt=""></picture><a href="https://github.com/TheBerwin/nightwave"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#nightwave"><img src="img/projects.svg#nightwave" align="top" alt="Nightwave FM: Your songs as a radio that never stops, plus an audiobook player. Runs on iPhone, Android, macOS, Windows."></picture></a><a href="https://github.com/TheBerwin/M-FPV-simulator"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#mfpv-simulator"><img src="img/projects.svg#mfpv-simulator" align="top" alt="MFPV Simulator: FPV drone simulator over a photorealistic 3D Earth. Runs on macOS, Windows."></picture></a><picture><source media="(max-width: 1300px)" srcset="img/none.svg"><img src="img/gap.svg" align="top" alt=""></picture><a href="https://github.com/TheBerwin/Monolit"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#monolit"><img src="img/projects.svg#monolit" align="top" alt="Monolit: Turns one line into a finished prompt for Nano Banana or Midjourney. Runs on iPhone, Android, macOS, Windows."></picture></a><a href="https://github.com/TheBerwin/Claude-auto-continue"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#claude-auto-continue"><img src="img/projects.svg#claude-auto-continue" align="top" alt="Claude Auto Continue: Picks your Claude chat up again after the usage limit resets. Runs on Browser with Tampermonkey."></picture></a><picture><source media="(max-width: 1300px)" srcset="img/none.svg"><img src="img/gap.svg" align="top" alt=""></picture><a href="https://github.com/TheBerwin/SLAJD"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#slajd"><img src="img/projects.svg#slajd" align="top" alt="SLAJD: Your text on a tram LED panel, and a teleprompter. Runs on iPhone, Android, macOS, Windows."></picture></a><a href="https://github.com/TheBerwin/playlist-sync-YT-Spotify"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#playlist-sync"><img src="img/projects.svg#playlist-sync" align="top" alt="Playlist Sync: Keeps Spotify and YouTube Music playlists the same. Runs on macOS, Windows, web."></picture></a><picture><source media="(max-width: 1300px)" srcset="img/none.svg"><img src="img/gap.svg" align="top" alt=""></picture><a href="https://github.com/TheBerwin/ios_dictation_advance"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#diktuj"><img src="img/projects.svg#diktuj" align="top" alt="Diktuj: Dictation that puts punctuated text right where you are typing. Runs on iPhone, macOS."></picture></a><a href="https://github.com/TheBerwin/macos_cleaner"><picture><source media="(max-width: 1300px)" srcset="img/projects-narrow.svg#macos-cleaner"><img src="img/projects.svg#macos-cleaner" align="top" alt="macOS Cleaner: Frees up disk space from caches, logs, builds and old app versions. Runs on macOS."></picture></a><picture><source media="(max-width: 1300px)" srcset="img/none.svg"><img src="img/gap.svg" align="top" alt=""></picture></p>

<p align="center"><a href="https://github.com/TheBerwin/APPS-BY-BERWIN"><img src="img/all-apps.webp" width="260" alt="All my apps in one place"></a></p>

## Languages

<p align="center"><picture>
<source media="(max-width: 600px)" srcset="img/languages-phone.svg">
<img src="img/languages.svg" width="100%" alt="Languages: Dart, Swift, Python, JavaScript, Monkey C, C, Java, PHP, Shell, PowerShell, HTML5, CSS3">
</picture></p>

## Tools

<p align="center"><picture>
<source media="(max-width: 600px)" srcset="img/tools-phone.svg">
<img src="img/tools.svg" width="100%" alt="Tools: Flutter, Connect IQ, Electron, Cesium, Tampermonkey, GitHub Actions, VS Code, Photoshop, DaVinci Resolve, Fusion 360, Blender, Topaz AI">
</picture></p>

## Activity

<p align="center"><img src="stats/stats.webp" width="100%" alt="Public GitHub activity: contributions, projects, stars, followers and most used languages"></p>
