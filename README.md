# Jenny-ComfyUI

这是 Jenny 的 ComfyUI 环境说明和模型清单，**不存模型权重**。模型由 Jenny 自己备份到云盘。

- 生成日期：2026-12-26
- 本机 ComfyUI 提交：`42664106`（上游 master，origin 保持 `comfyanonymous/ComfyUI`）
- 模型实际位置：`~/dev/ComfyUI-Models`（共 31 个权重文件、123.62 GB；另有 `configs/` 等 ComfyUI 自带文件的副本，不在清单里）
- 本机 ComfyUI 在 `~/dev/ComfyUI`；`~/dev/ComfyUI/models` 里只有上游占位文件和 5 个 custom node 目录的符号链接。

| 模型家族 | 文件数 | 大小 |
|---|---:|---:|
| Flux.1 schnell | 4 | 16.17 GB |
| Qwen-Image-Edit 2511 | 10 | 60.24 GB |
| Wan 2.1 I2V 14B | 6 | 45.76 GB |
| ReActor / 人脸检测 | 11 | 1.45 GB |

完整路径、每个文件的字节数、SHA256、修改时间见 [models.manifest.json](models.manifest.json)。

## 目录约定

```
~/dev/
  ComfyUI/                 # 上游源码，origin=comfyanonymous/ComfyUI
    extra_model_paths.yaml # 本机配置（被 .gitignore 忽略，不进上游仓库）
    models/                # 只留占位文件 + ReActor 需要的软链
  ComfyUI-Models/          # 模型（不进 git）
  Jenny-ComfyUI/           # 本仓库：说明、配置样例、清单、检查脚本
```

## 在另一台机器 / 重装后恢复

1. 拉取 ComfyUI 上游（到 `~/dev/ComfyUI`），装依赖。
2. 从云盘把模型目录还原到 `~/dev/ComfyUI-Models`（保持下面的子目录结构）。
3. 复制 `extra_model_paths.example.yaml` 到 `~/dev/ComfyUI/extra_model_paths.yaml`；如果模型不在 `~/dev/ComfyUI-Models`，改 `base_path`。
4. ReActor 等 custom nodes 的目录（`facerestore_models`、`insightface`、`nsfw_detector`、`ultralytics`、`facedetection`）不走这条额外路径，需要在 `~/dev/ComfyUI/models/` 里建同名软链：
   ```bash
   cd ~/dev/ComfyUI/models
   for d in facerestore_models insightface nsfw_detector ultralytics facedetection; do
     ln -sfn "../../ComfyUI-Models/$d" "$d"
   done
   ```
5. 检查文件是否齐全（`--sha` 很慢，平时可不加）：
   ```bash
   python3 scripts/verify_models.py --root ~/dev/ComfyUI-Models
   python3 scripts/verify_models.py --root ~/dev/ComfyUI-Models --sha
   ```
6. 启动 ComfyUI。启动日志应出现 `Adding extra search path ...`，模型下拉框里能看到原来的名字。

custom nodes 的名称、仓库与提交见 [custom_nodes.txt](custom_nodes.txt)。本仓库不包含模型来源与许可证的逐项核对；如果再分发某个模型，请先确认其来源和许可证。

## 本机已执行（2026-12-26）

- 原来的 `~/dev/ComfyUI/models` 整体移到 `~/dev/ComfyUI-Models`；`~/dev/ComfyUI/models` 保留上游占位文件，并为 `facerestore_models`、`insightface`、`nsfw_detector`、`ultralytics`、`facedetection` 建了指向新位置的软链接。
- 已在 `~/dev/ComfyUI/extra_model_paths.yaml` 写好本机配置（该文件不进上游仓库；`git status` 仍干净）。
- 用 `main.py --quick-test-for-ci --cpu --disable-partner-nodes` 启动自检通过（exit 0）。日志中出现 `Adding extra search path ... /Users/jenny/dev/ComfyUI-Models/...`，ReActor / WanVideoWrapper 等 custom node 正常加载；原有 KJNodes 的 PatchTritonVAE 因未安装 triton 被跳过的 warning 与本次移动无关。
- `python3 scripts/verify_models.py` 核对 31/31 文件大小一致；SHA256 已写入 `models.manifest.json`。
- 本仓库已推到 GitHub（main）。模型没有上传。
