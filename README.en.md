# Woosh

[简体中文](README.md) · English

## About

Generate sound effects from text or video. A reference clip can guide the timing of the generated audio against visible actions.

**Features**

- Sound effects guided by text or video
- Video input by file path or image batch
- Sound duration limit in seconds with `max_duration_s`

<a name="catalog"></a>

[Browse all 4 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Generate sound effects for on-screen action</summary>

1. Load the video clip.
2. Describe the sound effect.
3. Encode the prompt and sample.
4. Audition the audio against the video.

Nodes · [Woosh Video Loader](docs-en/ports-01.md#node-4) · [Woosh TextConditioning](docs-en/ports-01.md#node-1) · [Woosh Sampler](docs-en/ports-01.md#node-3)

![Generate sound effects for on-screen action (Chinese diagram)](docs-cn/art/workflow.svg)

![Woosh Video Loader wiring diagram](docs-cn/art/node-004.svg)

</details>

<details>
<summary>Wrap an image batch as video</summary>

Pass two solid `8 × 8` images through `image_batch` to build a video object with frame rate metadata.

Example node · [Woosh Video Loader](docs-en/ports-01.md#node-4)

![Wrap an image batch as video](docs-cn/art/node-004.svg)

</details>

<details>
<summary>Generate sound effects from video or text</summary>

![Generate sound effects from video or text](example_workflows/woosh_example_workflow.png)

</details>

## ComfyUI workflow

[Wrap an image batch as video · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/115-video-from-images.json)

The preview should contain `rate`.

[Generate sound effects from video or text · JSON](example_workflows/woosh_example_workflow.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-woosh-offline@0.2.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Woosh Sampler`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
