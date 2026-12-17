// Birds of a Feather - Paul's Flight — Asymmetric Side-Aligned Flight Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left to mirror the offset typography column of Birds of a Feather
// luthiery plates, with a fretboard bird-inlay accent strip and crimson-gold spine
// keeping the framed guitar artwork completely unobstructed.
// Edit here or with:
//   omarchy-shell lock editDesign my-prsflight
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(430, Math.round(width * 0.31))

  // Birds of a Feather — Bloodwood & Flamed Amber Palette
  readonly property color ebonyRosewood: "#120b0c"
  readonly property color agedMahogany: "#1d1113"
  readonly property color darkFretboard: "#291a1c"
  readonly property color flightPanel: Qt.rgba(18 / 255, 11 / 255, 12 / 255, 0.88)
  readonly property color mahoganyGlass: Qt.rgba(29 / 255, 17 / 255, 19 / 255, 0.92)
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
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Crisp wallpaper presentation (minimal blur/dim so framed guitar plates shine)
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.02
    dim: 0.06
    contrast: 0.02
    vignette: true
    vignetteTop: 0.10
    vignetteMiddle: 0.02
    vignetteBottom: 0.24
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Minimal Flamed Amber & Crimson Status Indicator
  Row {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 10
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowEbony
      shadowBlur: 0.85
      shadowVerticalOffset: 2
    }

    Rectangle {
      width: 6
      height: 6
      rotation: 45
      anchors.verticalCenter: parent.verticalCenter
      color: lock.activeInput ? lock.honeyAmber : lock.flamedAmber
    }

    Text {
      text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
      textFormat: Text.PlainText
      color: lock.flamedAmber
      font.family: Style.font.family
      font.pixelSize: Style.font.subtitle
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: lock.fingerprintConfigured
        ? lock.fingerprintHint(lock.tr("BIOMETRIC ARMED")).toUpperCase()
        : "PAUL'S FLIGHT  //  LOCKED"
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.warmCream, 0.88)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3.0
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 3. Asymmetric Side-Aligned Luthiery Typography & Auth Column
  Rectangle {
    id: flightBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 52
    radius: 2
    color: lock.flightPanel
    border.width: 2
    border.color: lock.withAlpha(lock.ivoryCream, 0.55)

    // Left vertical Bloodwood Crimson + Flamed Amber luthiery spine
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 5
      width: 3
      color: lock.crimsonHairline
    }

    // Fine inner golden-amber hairline frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 5
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.flamedAmber, 0.34)
    }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 28
      anchors.rightMargin: 24
      spacing: 12

      // Eyebrow label
      Text {
        visible: !lock.hideTime
        text: "BIRDS OF A FEATHER  •  PRS"
        textFormat: Text.PlainText
        color: lock.flamedAmber
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.86)
        font.weight: Font.DemiBold
        font.letterSpacing: 3.2
      }

      // Editorial Serif Clock in Warm Cream (#f2eae0)
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.warmCream
        font.family: lock.serifFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.9)
        font.weight: Font.Normal
        font.letterSpacing: 6
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.94
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowEbony
          shadowBlur: 0.9
          shadowVerticalOffset: 3
        }
      }

      // Subtle Fretboard Bird-Inlay Accent Strip (rosewood neck, ivory binding, frets & golden inlays)
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 22
        color: lock.withAlpha(lock.agedMahogany, 0.90)
        border.width: 1
        border.color: lock.withAlpha(lock.ivoryCream, 0.45)

        // Bone nut at left edge
        Rectangle {
          x: 4; y: 1; width: 2; height: parent.height - 2
          color: lock.warmCream
        }

        // 4 subtle metallic string lines across the fretboard strip
        Repeater {
          model: 4
          Rectangle {
            x: 6
            y: Math.round(4 + index * 4.5)
            width: parent.width - 8
            height: 1
            color: lock.withAlpha(lock.ivoryCream, 0.16)
          }
        }

        // Fret wires & golden bird-flight diamond inlays at classic PRS fret spacing
        Repeater {
          model: [0.13, 0.27, 0.40, 0.52, 0.64, 0.75, 0.86]
          Item {
            anchors.fill: parent
            Rectangle {
              x: Math.round(parent.width * modelData)
              y: 1
              width: 1
              height: parent.height - 2
              color: lock.withAlpha(lock.mutedRosewood, 0.45)
            }
            // Stylized golden bird-wing inlay chevrons in alternating frets
            Canvas {
              visible: index === 0 || index === 2 || index === 4 || index === 5 || index === 6
              x: Math.round(parent.width * modelData) - 18
              y: 4
              width: 14
              height: 14
              onPaint: {
                var ctx = getContext("2d")
                ctx.reset()
                ctx.fillStyle = lock.flamedAmber
                ctx.beginPath()
                ctx.moveTo(1, 8)
                ctx.quadraticCurveTo(5, 3, 7, 6)
                ctx.quadraticCurveTo(9, 2, 13, 4)
                ctx.quadraticCurveTo(10, 7, 8, 8)
                ctx.lineTo(10, 11)
                ctx.lineTo(7, 9)
                ctx.lineTo(3, 11)
                ctx.quadraticCurveTo(5, 9, 1, 8)
                ctx.closePath()
                ctx.fill()
              }
            }
          }
        }
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.bindingCream
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.00)
          font.weight: Font.DemiBold
          font.letterSpacing: 2.2
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.honeyAmber
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.8
        }
      }

      // Ebony Rosewood password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("Passcode")
        color: lock.mahoganyGlass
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

      // Subtle footer status indicator
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 12
          height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.flamedAmber
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  ENTER TO UNLOCK")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.brightCrimson : lock.withAlpha(lock.bindingCream, 0.80)
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
