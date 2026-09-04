# 面部特写路由与生成规则

仅在当前任务是正脸特写或侧脸特写时读取本文件。母图只提供人物身份、发型、妆容、领口和肩部造型，不继承母图的全身构图。

## 路由

- `正脸特写`、`正面头像`、`面部特写`、`脸部特写`、`头像`、`头肩照`、`大头照`、`headshot`、`frontal portrait close-up`：生成正脸特写。
- `侧脸特写`、`三分之二侧脸`、`45度头像`、`侧面头像`、`profile`、`three-quarter portrait`：生成侧脸特写。未指定角度时使用 45-70 度三分之二侧脸；只有明确要求纯侧脸或 profile 时才使用 80-90 度真侧面。
- 泛指的“头像/特写”和明确角度同时出现时，以明确角度为准。
- 用户直接指定特写时，指定画面优先于默认顺序。已有有效母图就直接生成特写，不重复生成母图、正面全身或其他中间画面。
- 只修改表情、眼神、灯光、裁切、镜头或皮肤细节时，重做当前特写；修改人物身份、骨相、年龄、发型、服装、身体比例或整体风格时，先重做母图。

## 风格硬路由

先判断用户当前文字是否明确指定输出风格：

1. 用户明确说出具体风格，或明确要求“保留参考图画风”“按这张图的风格”，才启用该风格。
2. 其他情况一律使用真人化路由。动漫、插画、游戏、3D、黏土、玩偶或其他虚拟参考只用于提取身份、五官关系、发型轮廓、配色、服装结构和标志性细节，再转译为真实人类骨骼、自然组织形态与可实际存在的材质。
3. “参考这张图”“按这个角色制作”只表示参考内容，不等于要求保留原画风。

默认真人化描述：

```text
photorealistic live-action human, real human anatomy and bone structure, physically plausible skin, hair, eyes and fabric, practical cinematic studio portrait photography, not anime, not illustration, not CGI, not 3D render, not doll, not mannequin
```

## 构图锁定

- 画幅固定为 1:1。
- 只出现一位人物、一个头部、一个视角。
- 从完整头顶裁到肩颈或少量上胸，面部占据主要画面；不裁掉头顶、下巴或主要发型轮廓。
- 相机与眼睛接近同一高度，使用自然人像透视；不得继承 `9:16`、站立、从头到鞋、全身或服装长图构图。
- 正脸特写：面部中轴正对镜头，双眼清晰可见，不转成三分之二侧脸。
- 三分之二侧脸：头部转动 45-70 度并看向画外，保持近眼、远眼、鼻梁和下颌轮廓的真实透视。
- 真侧脸：仅在用户明确要求时使用 80-90 度侧面角度，以单眼可见和清晰额鼻唇颏轮廓为准。

## 身份与真人化转译

- 锁定脸型、下颌线、眉眼结构、眼型与虹膜颜色、鼻梁高度与鼻翼宽度、唇形、肤色、年龄感、自然不对称，以及痣、疤痕等身份标志。
- 锁定发型结构、长度、刘海、发缝、发色、发饰、妆容或胡须，以及领口和肩部服装。
- 虚拟人物的夸张大眼、极小鼻口、尖锐下巴或不可能头身结构要转成可真实存在的人体比例，同时保留其可辨识的相对特征和气质。
- 服装与配饰转为真实布料、皮革、金属、塑料、刺绣或其他符合设计意图的物理材质。

## 面部渲染描述

默认真人化路由必须完整保留以下原始面部质感提示词。用户明确指定非真人风格，或明确要求干净商业棚拍、无噪点、磨皮或均匀柔光时，按其要求替换：

```text
面部特征：可见毛孔细纹，自然红润感，面部要有明暗变化，不要均匀受光，有光影颗粒，灰尘噪点，不要干净无层次。
```

真人化路由同时加入：

- 真实皮肤微表面、细小绒毛、自然次表面散射和克制的皮脂高光，不出现蜡像、塑料皮肤或过度磨皮。
- 虹膜纹理、湿润角膜与自然眼神光；眼神光的方向和形状必须与主光源一致。
- 使用有方向的三分之四柔和主光，保留阴影侧、鼻影、眼窝和下颌的自然明暗过渡，不使用均匀正面填平光。
- 使用约 85mm 的人像透视、眼平机位与适度浅景深；双眼和主要面部平面保持清晰，耳朵与背景可自然渐虚。

面部渲染描述二选一：

```text
[REAL_FACE_RENDER] = realistic skin microtexture and peach fuzz, natural subsurface scattering, restrained natural skin highlights, detailed irises, moist corneal reflections and catchlights consistent with the key light, directional three-quarter soft key light with retained shadow-side modeling, natural nose eye-socket and jaw shadows, approximately 85mm portrait-lens perspective, moderate shallow depth of field with the visible eyes and main facial plane sharp. 面部特征：可见毛孔细纹，自然红润感，面部要有明暗变化，不要均匀受光，有光影颗粒，灰尘噪点，不要干净无层次。
[EXPLICIT_FACE_RENDER] = facial rendering, linework, material treatment, lighting and depth cues consistent with the user's explicit style while preserving identity, facial structure and the routed view angle
```

## 提示词模板

生成前必须解析 `[STYLE_CLAUSE]`、`[FACE_RENDER_CLAUSE]` 与 `[BACKGROUND_CLAUSE]`，最终提示词不能残留占位符。未明确指定风格时，`[STYLE_CLAUSE]` 使用默认真人化描述，`[FACE_RENDER_CLAUSE]` 使用 `[REAL_FACE_RENDER]`；用户明确指定非真人风格时，两项都切换到用户风格和 `[EXPLICIT_FACE_RENDER]`。不得混用两条路线。

正脸特写：

```text
one newly generated single image, [STYLE_CLAUSE], identity and styling anchored to the approved master reference, square 1:1 head-and-shoulders close-up, complete crown of head visible, crop ending at the shoulders or a small amount of upper chest, face fills most of the frame, eye-level camera, direct frontal head orientation, facial axis facing the camera, both eyes clearly visible, same facial identity, age, facial proportions, skin tone, hairstyle, makeup, outfit collar and shoulder details, [FACE_RENDER_CLAUSE], [BACKGROUND_CLAUSE], one character, one head, one view, no full body, no standing pose, no collage, no grid, no split screen, no multi-panel layout, no contact sheet, no text, no watermark, no logo, no border
```

三分之二侧脸特写：

```text
one newly generated single image, [STYLE_CLAUSE], identity and styling anchored to the approved master reference, square 1:1 three-quarter head-and-shoulders close-up, complete crown of head visible, crop ending at the shoulders or a small amount of upper chest, face and head fill most of the frame, eye-level camera, head turned 45-70 degrees and gaze directed out of frame, realistic near-eye far-eye nose-bridge and jaw perspective, same facial identity, age, facial proportions, skin tone, hairstyle direction, makeup, outfit collar and shoulder details, [FACE_RENDER_CLAUSE], [BACKGROUND_CLAUSE], one character, one head, one view, no frontal pose, no full body, no standing pose, no collage, no grid, no split screen, no multi-panel layout, no contact sheet, no text, no watermark, no logo, no border
```

用户明确要求真侧脸时，仅把模板中的角度与可见眼睛规则替换为：

```text
true 80-90-degree profile close-up, one eye visible, clear forehead-nose-lips-chin silhouette
```

## 验收

- 输出是 1:1 头肩特写，完整头顶可见，画面不延伸到胸部以下，不是全身图。
- 正脸、三分之二侧脸或真侧脸角度与当前路由一致。
- 人物身份、发型、妆容、领口和肩部造型与母图一致。
- 未指定其他风格时，结果必须像真实演员的摄影肖像，不保留动漫描线、插画笔触、CG 渲染、玩偶或人台质感。
- 皮肤、眼睛和头发具有真实微观细节，眼神光与主光一致，面部有明确但自然的明暗塑形。
- 失败时只重做当前特写，不回退或重复母图。
