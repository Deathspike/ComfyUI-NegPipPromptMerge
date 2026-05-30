# ComfyUI-NegPipPromptMerge

This _custom node_ compiles positive and negative prompt inputs into a positive CLIP output and an empty negative CLIP output. The negative prompt is converted into negative-weighted tags and folded into the positive prompt, so all conditioning lives in the positive CLIP. This is useful for guidance-distilled models where the negative CLIP input may still exist, but is not used or respected, while negative conditioning can still be expressed through [NegPip](https://github.com/pamparamm/ComfyUI-ppm)-style negative weights.


## 🛠️ Okay! How do I install this thing?

Good question! You can install in two ways:

### Option 1 - ComfyUI Manager (Recommended)

1. Open **ComfyUI Manager**.
2. Go to **Custom Nodes Manager**.
3. Search for **NegPipPromptMerge** by **Deathspike**.
4. Click **Install** and choose **latest**.
5. Restart ComfyUI.

### Option 2 - Manual Installation

1. Open **Command Prompt** (_Windows_) or **Terminal** (_macOS/Linux_).
2. Navigate to your **custom_nodes** directory: `cd /path/to/comfyui/custom_nodes`
3. **Clone** this repository: `git clone https://github.com/Deathspike/ComfyUI-NegPipPromptMerge`
4. Restart ComfyUI.

> [!WARNING]
> You **must** place the [NegPip](https://github.com/pamparamm/ComfyUI-ppm) node before _NegPipPromptMerge_ in your workflow. Without NegPip, negative weights will not be applied.

## 🌐 Community

If you enjoy _NegPipPromptMerge_, check out more of my work:

* 👉 _Civitai_: https://civitai.com/user/Deathspike
* 🛠️ _GitHub_: https://github.com/Deathspike

Got questions or want to show off something you made with _NegPipPromptMerge_?

* 💬 Join our anime [Discord](https://discord.gg/zSR5FcYWWE). I’m **@Deathspike**, and I’d love to hear from you!
