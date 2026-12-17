// Birds of a Feather - Paul's Flight — Centered PRS Showcase Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered editorial serif title & clock framed by warm ivory double
// borders (#e8dfd1) and a crisp crimson hairline (#8c1d24) over Deep Ebony
// Rosewood (#120b0c), with Flamed Amber Gold (#d9a43b) corner accents, date,
// and live weather readout.
// Edit here or with:
//   omarchy-shell lock editDesign my-prsshowcase
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 3

  // Birds of a Feather — Bloodwood & Flamed Amber Palette
  readonly property color ebonyRosewood: "#120b0c"
  readonly property color agedMahogany: "#1d1113"
  readonly property color darkFretboard: "#291a1c"
  readonly property color burstWine: "#331619"
  readonly property color cardScrim: Qt.rgba(18 / 255, 11 / 255, 12 / 255, 0.89)
  readonly property color inputFill: Qt.rgba(29 / 255, 17 / 255, 19 / 255, 0.92)
  readonly property color shadowEbony: Qt.rgba(6 / 255, 2 / 255, 3 / 255, 0.94)
  readonly property color ivoryCream: "#e8dfd1"
  readonly property color bindingCream: "#ebe2d8"
  readonly property color warmCream: "#f2eae0"
  readonly property color pearlInlay: "#f7f1e8"
  readonly property color flamedAmber: "#d9a43b"
  readonly property color honeyAmber: "#f0be59"
  readonly property color crimsonHairline: "#8c1d24"
  readonly property color bloodwoodCrimson: "#a8242c"
  readonly property color brightCrimson: "#cf3a43"
  readonly property color mutedRosewood: "#8a7572"
  readonly property color rosewoodSlate: "#9e8c87"

  readonly property string serifFont: {
    var fams = Qt.fontFamilies()
    var preferred = [
      "Bodoni MT",
      "Baskerville Old Face",
      "Garamond",
      "Georgia",
      "Liberation Serif"
    ]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return Style.font.family
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  //  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Birds of a Feather wallpaper with subtle crimson-ebony studio vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.08
    dim: 0.22
    contrast: 0.04
    vignette: true
    vignetteTop: 0.26
    vignetteMiddle: 0.04
    vignetteBottom: 0.32
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Luthiery Crimson & Ivory Showcase Title & Clock Card
  Rectangle {
    id: showcaseCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(showcaseCol.implicitWidth + 132, 540)
    height: showcaseCol.implicitHeight + 70
    radius: 2
    color: lock.cardScrim
    border.width: 2
    border.color: lock.withAlpha(lock.ivoryCream, 0.72)
    clip: true

    // Crisp crimson hairline inner border (#8c1d24)
    Rectangle {
      anchors.fill: parent
      anchors.margins: 7
      radius: 1
      color: "transparent"
      border.width: 2
      border.color: lock.crimsonHairline
    }

    // Subtle Flamed Amber Gold corner brackets
    Rectangle { x: 14; y: 14; width: 16; height: 2; color: lock.flamedAmber }
    Rectangle { x: 14; y: 14; width: 2; height: 16; color: lock.flamedAmber }
    Rectangle { x: parent.width - 30; y: 14; width: 16; height: 2; color: lock.flamedAmber }
    Rectangle { x: parent.width - 16; y: 14; width: 2; height: 16; color: lock.flamedAmber }
    Rectangle { x: 14; y: parent.height - 16; width: 16; height: 2; color: lock.flamedAmber }
    Rectangle { x: 14; y: parent.height - 30; width: 2; height: 16; color: lock.flamedAmber }
    Rectangle { x: parent.width - 30; y: parent.height - 16; width: 16; height: 2; color: lock.flamedAmber }
    Rectangle { x: parent.width - 16; y: parent.height - 30; width: 2; height: 16; color: lock.flamedAmber }

    Column {
      id: showcaseCol
      anchors.centerIn: parent
      spacing: 10

      // Luthiery masthead eyebrow
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 14

        Rectangle {
          width: 28; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.flamedAmber
        }

        Text {
          text: "BIRDS OF A FEATHER  •  PAUL'S FLIGHT"
          textFormat: Text.PlainText
          color: lock.flamedAmber
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.90)
          font.weight: Font.DemiBold
          font.letterSpacing: 3.6
        }

        Rectangle {
          width: 28; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.flamedAmber
        }
      }

      // Editorial Serif Clock in Warm Cream (#f2eae0)
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.warmCream
        font.family: lock.serifFont
        font.pixelSize: Math.round(Style.font.baseSize * 8.0)
        font.weight: Font.Normal
        font.letterSpacing: 14
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowEbony
          shadowBlur: 0.9
          shadowScale: 1.02
          shadowVerticalOffset: 3
        }
      }

      // Thin golden-yellow horizontal divider with honey-amber diamond inlay
      Item {
        anchors.horizontalCenter: parent.horizontalCenter
        width: Math.min(showcaseCard.width - 104, 410)
        height: 10

        Rectangle {
          anchors.verticalCenter: parent.verticalCenter
          width: parent.width
          height: 1
          color: lock.flamedAmber
        }

        Rectangle {
          anchors.centerIn: parent
          width: 6
          height: 6
          rotation: 45
          color: lock.honeyAmber
        }
      }

      // Tracked date readout
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.bindingCream
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.08)
        font.weight: Font.DemiBold
        font.letterSpacing: 3.0
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.honeyAmber
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.98)
        font.letterSpacing: 2.2
      }
    }
  }

  // 3. Centered Ebony Rosewood Password Field & Footer
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.16)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 360
      height: 50
      radius: 2
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER PASSCODE")
      color: lock.inputFill
      textColor: lock.honeyAmber
      mutedColor: lock.mutedRosewood
      accentColor: lock.honeyAmber
      errorColor: lock.brightCrimson
      outlineColor: lock.activeInput ? lock.honeyAmber : lock.flamedAmber
      outlineErrorColor: lock.bloodwoodCrimson
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.pearlInlay : lock.honeyAmber
    }

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  FLAMED MAPLE & BIRD INLAYS")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.withAlpha(lock.rosewoodSlate, 0.94)
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.92)
      font.weight: Font.DemiBold
      font.letterSpacing: 3.0
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowEbony
        shadowBlur: 0.9
        shadowVerticalOffset: 2
      }
    }
  }
}
