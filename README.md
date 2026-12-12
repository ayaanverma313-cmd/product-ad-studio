# Product Ad Studio

**Your product photos → a storyboard you can change → an editable Blender ad.**

![Three moments from the fictional MIRA 01 Blender sample](demo/mira.jpg)

*Detail, reveal, hold. Three frames from the five-second MIRA 01 preview.*

## Install in Codex

Use Codex with local file and command access, Python 3 for the installer and [Blender](https://www.blender.org/download/) with Cycles and H.264 support. The sample targets Blender 5.2. The skill and Blender are free. Your Codex or model access may have separate costs. Rendering runs locally without a paid generation service, extra add-ons or API keys.

Paste this line into Codex.

```text
$skill-installer install https://github.com/ayaanverma313-cmd/product-ad-studio/tree/main/product-ad-studio
```

Start a new chat after installation. If Blender is outside the usual installation folders, give Codex the path to its executable.

## Make your first ad

1. Attach a few clear photos of the same product. Start with a straight-on view. Add a three-quarter angle, side view and label close-up for better accuracy.
2. Send the following prompt.

   ```text
   Make a product ad from these photos. Use Blender.
   ```

3. Review the shot timings, framing, movement and copy. Try “Keep the camera on the front and hold the label for the last second.” Each revision needs fresh approval.
4. When the latest board looks right, send this in a separate message.

   ```text
   Go ahead and render it
   ```

Codex saves a storyboard first. After approval, it builds a scene and renders a silent vertical H.264 MP4 alongside the editable `.blend`. The standard target is 6 seconds at 1080 × 1920 and 24 fps. Ask for **short preview mode** before approval to reduce render time.

## Fast live demo

No photos handy? Start a new chat and paste this.

```text
$product-ad-studio Use the built-in MIRA 01 sample in short preview mode. Show me the storyboard.
```

Approve with the same render message above. The [sample script](product-ad-studio/scripts/sample.py) builds the bottle, lettering, lighting and camera from scratch. Expect `MIRA.blend` and `MIRA.mp4` in a new folder. This preview uses 60 frames at 288 × 512 and 12 fps. Speed depends on your hardware.

## How close will it look?

For your own photos, [the skill](product-ad-studio/SKILL.md) guides Codex to write a custom Blender scene. The bundled script only renders MIRA. Photos guide the model's proportions and materials. Hidden surfaces, tiny print and reflective packaging can require corrections. Supply dimensions and artwork you have permission to use when precision matters.

[MIT license](LICENSE) for the original skill, demo and code.
