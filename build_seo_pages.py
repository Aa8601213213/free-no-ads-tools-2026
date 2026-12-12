# -*- coding: utf-8 -*-
"""
Static Programmatic SEO Page Generator for free-no-ads-tools-2026.
Generates 12 high-intent bilingual (ZH + EN) software comparison landing pages,
updates index.html with internal link cards, and writes sitemap.xml & robots.txt.
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

BASE_URL = "https://aa8601213213.github.io/free-no-ads-tools-2026"
YOUTUBE_URL = "https://www.youtube.com/channel/UC8QCqAvwz2f_v2i-WXO131w"
X_URL = "https://x.com/GDYJYNK"
OFFLINE_TOOLS_URL = "https://aa8601213213.github.io/offline-pro-tools/"
LASTMOD = "2026-12-13"

PAGES: list[dict[str, Any]] = [
    {
        "slug": "free-adobe-acrobat-alternative",
        "category": "PDF 办公",
        "paid_name": "Adobe Acrobat Pro / WPS 会员",
        "free_name": "PDF24 Tools & Creator",
        "free_url": "https://tools.pdf24.org/",
        "badge": "PDF 免费平替 · 无水印 · 支持离线桌面版",
        "title": "2026 免费替代 Adobe Acrobat 与 WPS 会员：PDF24 无水印全能工具实测 | Best Free Adobe Acrobat Alternative",
        "h1": "2026 告别 Adobe Acrobat 与 WPS 收费：PDF24 永久免费无水印替代方案",
        "subtitle": "合并、拆分、压缩、OCR 文字识别、PDF 转 Word/Excel 全部免费，既支持网页秒用也提供 100% 本地离线 Windows 桌面版。",
        "meta_desc": "Adobe Acrobat Pro 订阅太贵、WPS 导出 PDF 要会员？实测免费无广告神器 PDF24 Tools 与离线桌面版，附完整功能对比表、离线配置步骤与隐私安全 FAQ。",
        "keywords": "Adobe Acrobat 免费替代,免费PDF编辑无水印,WPS会员平替,PDF24下载,free Adobe Acrobat alternative,free PDF editor no watermark,PDF24 Creator",
        "card_title": "Adobe Acrobat / WPS 免费平替",
        "card_sub": "PDF24 Tools：无水印合并压缩、OCR 与离线桌面端完整对比",
        "verdict": "如果你只需要合并拆分、无损压缩、页面重排、加签章、OCR 识别与格式互转，PDF24 Creator（本地桌面版）可以覆盖 90% 日常办公场景，且完全免费、无文件页数限制、不强制上传云端。",
        "compare_headers": ["对比维度", "PDF24 Tools / Creator（推荐）", "Adobe Acrobat Pro", "WPS PDF 会员"],
        "compare_rows": [
            ["价格与订阅", "永久免费（个人与商用均免费）", "约 $19.99/月（按年订阅）", "超级会员约 ¥148–¥248/年"],
            ["广告与水印", "0 广告、0 水印、无页数限制", "无广告、无水印", "非会员导出限制页数或弹窗催费"],
            ["离线本地处理", "支持（PDF24 Creator 100% 本地运算）", "支持本地桌面端", "部分转换需联网云端处理"],
            ["核心功能覆盖", "合并/拆分/压缩/OCR/转 Word/加密/签章", "全功能 + 深度表单/印前校对", "常规编辑与格式转换"],
            ["安装包体积", "约 200MB（内置 Ghostscript/OCR）", "超过 1.5GB + 后台常驻服务", "约 300MB+（附带多组件服务）"],
            ["隐私合规性", "离线版不上传服务器；网页版 1 小时自动删", "云同步默认开启", "云文档与账号强绑定"],
        ],
        "steps": [
            ("选择网页版或离线桌面版", "临时处理非敏感文件直接打开 tools.pdf24.org；涉及合同、财务报表或身份证扫描件，直接下载安装 PDF24 Creator Windows 本地桌面版。"),
            ("安装时取消非必要虚拟打印机（可选）", "运行官方安装包，若不需要将任意文档“打印为 PDF”，可在向导中保持默认或按需勾选，全程无捆绑流氓软件。"),
            ("使用「PDF 工具箱」一键批处理", "打开桌面端 PDF24 Toolbox，拖入多个 PDF 文件即可直接拖拽合并、旋转单页、按 DPI 自定义压缩体积（常用 150 DPI 即可缩小 70% 体积且字迹清晰）。"),
            ("启用本地 OCR 提取扫描件文字", "点击「OCR 识别 PDF」，首次使用时勾选中文简体语言包（chi_sim），之后即可断网识别扫描合同并生成可复制文本的双层 PDF。"),
        ],
        "tips": [
            "批量压缩扫描件时，将图片质量设为 75%、DPI 设为 144，通常能把 50MB 合同压到 4MB 以内且打印无锯齿。",
            "需要深度修改 PDF 内嵌排版（类似 Word 直接改段落）时，可先用 PDF24 转 DOCX，再用免费 LibreOffice 修改后重新导出 PDF。",
            "切勿在搜索引擎点击标有「广告/赞助」的仿冒下载站，认准官方域名 tools.pdf24.org。",
        ],
        "faqs": [
            ("PDF24 真的完全免费且可以商用吗？", "是的。根据 PDF24 官方许可，PDF24 Creator 与在线工具对个人用户和企业商业办公均永久免费，没有任何隐藏水印或强制付费墙。"),
            ("用 PDF24 处理机密合同安全吗？", "如果处理敏感或机密文档，强烈建议下载 PDF24 Creator 离线桌面版。桌面版的所有合并、加密、压缩与 OCR 都在你的本机 CPU 完成，文件不会离开你的电脑。"),
            ("PDF24 能完全替代 Adobe Acrobat Pro 的哪些功能，又有哪些局限？", "日常 90% 的操作（合并、拆分、压缩、加水印、签名、转 Word/图片、OCR）均可完美替代；仅专业印刷级 CMYK 预检、复杂 JavaScript 交互表单仍建议保留 Acrobat Pro。"),
            ("PDF24 支持 macOS 或 Linux 吗？", "PDF24 Creator 桌面端目前原生支持 Windows；macOS 和 Linux 用户可直接使用 PDF24 网页版（德国服务器处理并在 1 小时内自动销毁），或搭配开源的 Stirling-PDF 本地自托管。"),
        ],
        "related": ["free-microsoft-office-alternative", "free-wetransfer-10gb-alternative", "free-winrar-no-ads-alternative"],
    },
    {
        "slug": "free-wetransfer-10gb-alternative",
        "category": "文件传输",
        "paid_name": "WeTransfer / 限速网盘",
        "free_name": "Wormhole",
        "free_url": "https://wormhole.app/",
        "badge": "10GB 免登录 · 端到端加密 · 阅后即焚",
        "title": "2026 免费替代 WeTransfer 与限速网盘：Wormhole 10GB 端到端加密传大文件 | Free WeTransfer 10GB Alternative",
        "h1": "2026 免费替代 WeTransfer（突破 2GB 限制）：Wormhole 10GB 加密大文件闪传",
        "subtitle": "无需注册账号、不限速、最高支持 10GB 单次传输，浏览器端到端加密，文件 24 小时或达到下载次数后自动销毁。",
        "meta_desc": "WeTransfer 免费版仅限 2GB、国内网盘下载限速 100KB/s？实测免费无广告神器 Wormhole：免注册支持 10GB、端到端加密与流式边传边下，附完整对比与操作指南。",
        "keywords": "WeTransfer 免费替代,免费传大文件10GB,免登录临时网盘,端到端加密传文件,free WeTransfer alternative 10GB,Wormhole file transfer",
        "card_title": "WeTransfer / 限速网盘平替",
        "card_sub": "Wormhole：免注册 10GB 加密传输、边传边下与 24h 自动销毁",
        "verdict": "给异地客户、同事或朋友发几个 G 的视频素材、设计工程包时，Wormhole 是最省心的浏览器方案：打开网页拖入文件即生成链接与二维码，对方免登录满速直下，且服务端无法解密文件内容。",
        "compare_headers": ["对比维度", "Wormhole（推荐）", "WeTransfer 免费版", "常见国内免费网盘"],
        "compare_rows": [
            ["单次传输上限", "最高 10GB（5GB 以上走 P2P 实时流式）", "仅 2GB（免费版限制）", "通常 4GB 左右，大文件需开会员"],
            ["是否需要注册登录", "完全免注册、免登录", "需邮箱验证码确认", "双方均需登录 App 才能下载"],
            ["下载速度", "不限速（取决于双方带宽）", "不限速", "非会员常被限速至 100–300KB/s"],
            ["加密与隐私", "浏览器端到端加密（密钥在 # 锚点中）", "传输加密，非端到端零知识", "服务器端明文审查与哈希比对"],
            ["过期销毁机制", "24 小时或自定义下载次数后自动销毁", "7 天过期（免费版不可改）", "长期留存需手动清理"],
            ["广告与客户端", "纯净无广告、纯网页零安装", "全屏背景商业广告", "强制下载客户端 + 弹窗广告"],
        ],
        "steps": [
            ("打开 Wormhole 网页并拖入文件", "在任意现代浏览器访问 wormhole.app，直接把单个文件或多个文件夹拖入页面中央（单文件或多文件总计可达 10GB）。"),
            ("理解 5GB 分界线：云端缓存 vs P2P 直连", "5GB 以内文件会加密暂存至服务器（保留 24 小时，你关掉网页对方也能下）；超过 5GB（5GB–10GB）采用流式 P2P，需保持你的浏览器标签页开启直至对方下载完毕。"),
            ("复制链接或分享二维码", "上传开始的同时就会立刻生成分享链接（支持边传边下，无需等 100% 传完才发链接），复制发送给对方即可。"),
            ("收件方免登录一键下载", "对方点开链接后浏览器在本地自动解密并保存原文件，无需注册账号也不需安装任何插件。"),
        ],
        "tips": [
            "Wormhole 的解密密钥放在 URL 的 `#` 井号后面，浏览器不会把 `#` 后的内容发给服务器，因此转发链接时请务必复制完整网址。",
            "如果在同一局域网（同一 Wi-Fi）传几十 GB 超大素材，建议直接用 LocalSend，无需走公网带宽，内网速度可达 50–100MB/s。",
            "重要资料请务必自己保留本地副本，Wormhole 定位为临时中转站，到期即彻底销毁无法找回。",
        ],
        "faqs": [
            ("Wormhole 传 10GB 文件真的不要钱吗？", "是的，Wormhole 目前对所有用户免费开放最高 10GB 的端到端加密传输，无需绑定信用卡或注册账户。"),
            ("为什么超过 5GB 时不能关闭浏览器？", "为了控制服务器存储成本同时提供免费大文件传输，Wormhole 对 5GB 以下文件提供 24 小时加密暂存；对 5GB–10GB 文件启用实时 P2P 流式传输，发送端浏览器需在线直到接收端完成下载。"),
            ("Wormhole 服务器能看到我传的文件内容吗？", "不能。文件在离开你的浏览器前就已通过 AES 加密，解密密钥仅存在于分享链接的 URL Fragment（# 之后），服务器从未收到过密钥。"),
            ("手机和电脑之间也能用 Wormhole 吗？", "完全可以。Wormhole 自动生成二维码，手机扫码即可直接下载原图、原画视频或压缩包，不压缩画质。"),
        ],
        "related": ["free-airdrop-windows-android", "free-winrar-no-ads-alternative", "free-video-compressor-handbrake"],
    },
    {
        "slug": "free-airdrop-windows-android",
        "category": "跨平台互传",
        "paid_name": "Apple AirDrop / 微信文件助手",
        "free_name": "LocalSend & PairDrop",
        "free_url": "https://localsend.org/",
        "badge": "开源全平台 · 局域网满速 · 不压画质",
        "title": "2026 Windows 与安卓免费替代 AirDrop：LocalSend + PairDrop 局域网满速互传 | Free AirDrop for Windows & Android",
        "h1": "2026 Windows / 安卓 / iPhone 跨平台 AirDrop 免费平替：LocalSend 与 PairDrop",
        "subtitle": "告别微信传图被压缩、数据线找不到与 200MB 限制！开源免费的局域网原图原画满速互传，断网也能用。",
        "meta_desc": "Windows 电脑和 iPhone/安卓手机怎么像 AirDrop 一样免流量互传原图和大视频？实测开源神器 LocalSend 与免安装网页版 PairDrop，附防火墙放行与实战指南。",
        "keywords": "Windows AirDrop 替代,安卓和iPhone互传文件,LocalSend 教程,PairDrop,free AirDrop for Windows and Android,LAN file transfer",
        "card_title": "Windows/安卓 AirDrop 平替",
        "card_sub": "LocalSend + PairDrop：跨系统局域网满速传原图视频，零压缩",
        "verdict": "常驻设备首选开源的 LocalSend（Win/macOS/Linux/iOS/Android 全端覆盖，局域网跑满千兆 Wi-Fi）；临时借用别人电脑不想装软件，则直接打开浏览器访问 PairDrop（pairdrop.net）即开即传。",
        "compare_headers": ["对比维度", "LocalSend（装机首选）", "PairDrop（免装网页版）", "微信文件传输助手"],
        "compare_rows": [
            ["跨平台支持", "Win / macOS / Linux / iOS / Android", "任意带浏览器的设备（支持 PWA）", "全平台（需登录同一账号）"],
            ["文件大小限制", "无上限（实测几十 GB 稳定传输）", "受限于浏览器内存（建议单次 <2GB）", "单文件限 1GB，大视频极慢"],
            ["传输速度", "局域网满速（5G Wi-Fi 约 40–90MB/s）", "局域网 WebRTC 直连满速", "绕公网服务器，常被限速且耗流量"],
            ["画质与原图", "100% 原文件字节级无损", "100% 原文件无损", "默认压缩图片与视频分辨率"],
            ["隐私与联网要求", "纯局域网 HTTPS 加密，断外网可用", "局域网 P2P，也支持公网配对房间", "经由公网服务器中转存储"],
            ["费用与广告", "开源 MIT/Apache 免费、0 广告", "开源 GPL 免费、0 广告", "免费但绑定生态且占存储空间"],
        ],
        "steps": [
            ("确保收发设备处于同一 Wi-Fi / 路由器", "手机和电脑连入同一个局域网（若路由器开启了「AP 隔离」，需在路由器后台关闭，或改用手机热点直连电脑）。"),
            ("两端安装 LocalSend（或打开 PairDrop）", "访问 localsend.org 下载对应系统安装包；若对方设备不方便装 App，双方同时打开浏览器访问 pairdrop.net 即可自动发现彼此。"),
            ("勾选文件、文件夹或剪贴板文本一键发送", "在 LocalSend 切换到「发送」，选择照片、视频、整个文件夹或直接粘贴文字，点击下方自动发现的设备昵称，接收端点击「接受」即满速写入。"),
            ("高频用户开启「快速保存」", "在自己常用的两台设备里，可临时打开「快速保存（仅限收藏设备）」，之后传图连确认弹窗都不用点，体验几乎等同原生 AirDrop。"),
        ],
        "tips": [
            "如果 Windows 搜不到手机，90% 是 Windows 防火墙拦截了 53317 端口：将当前 Wi-Fi 网络配置从「公用网络」改为「专用网络」，并允许 LocalSend 通过防火墙即可秒连。",
            "传上百张照片或大工程文件夹时，LocalSend 直接支持选文件夹并保留目录结构，远比微信逐张勾选高效。",
            "在公司内网存在设备隔离时，可在 PairDrop 点击右上角「加入临时公开房间」，输入 6 位配对码即可穿透互传。",
        ],
        "faqs": [
            ("LocalSend 传文件需要消耗手机流量吗？", "完全不消耗公网流量。LocalSend 仅通过本地路由器 Wi-Fi 局域网传输，即使拔掉宽带网线只要局域网通畅依然可以满速互传。"),
            ("LocalSend 和 PairDrop 应该怎么选？", "自己的主力电脑和手机强烈建议装 LocalSend，支持后台大文件夹和几十 GB 视频稳定传输；临时给同事、打印店电脑传文件不方便装软件时，用浏览器打开 PairDrop 最快。"),
            ("LocalSend 传输过程会被局域网其他人窃听吗？", "不会。LocalSend 在局域网内默认生成动态 TLS/HTTPS 证书对传输流进行端到端加密，并支持开启 PIN 码验证。"),
            ("iPhone 传给 Windows 时 HEIC 照片会自动转换吗？", "LocalSend 默认完整保留原始文件与 EXIF 拍摄信息，不会偷偷压缩或抹除时间戳；如需兼容老旧看图软件，可在 Windows 免费安装微软商店 HEIF 扩展或用看图工具查看。"),
        ],
        "related": ["free-wetransfer-10gb-alternative", "free-teamviewer-alternative-rustdesk", "free-video-compressor-handbrake"],
    },
    {
        "slug": "free-treesize-disk-analyzer",
        "category": "Windows 提速",
        "paid_name": "TreeSize Pro / WinDirStat",
        "free_name": "WizTree",
        "free_url": "https://diskanalyzer.com/",
        "badge": "MFT 秒级扫描 · C 盘爆红救星 · 绿色便携",
        "title": "2026 免费替代 TreeSize 与 WinDirStat：WizTree 3 秒扫完 1TB C 盘空间 | Free TreeSize Alternative",
        "h1": "2026 C 盘爆红救星：比 TreeSize 和 WinDirStat 快 40 倍的 WizTree 免费实战",
        "subtitle": "直接读取 NTFS 主文件表（MFT），3–5 秒扫完整个 1TB 固态硬盘，用树状色块一眼揪出隐藏的几十 GB 垃圾缓存。",
        "meta_desc": "C 盘莫名其妙爆红却不知道什么占了空间？WinDirStat 太慢、TreeSize 专业版收费？实测免费神器 WizTree：3 秒扫描全盘、定位微信/休眠/更新缓存，附安全清理清单。",
        "keywords": "TreeSize 免费替代,C盘空间清理工具,WizTree 教程,WinDirStat 替代,free TreeSize alternative,fastest Windows disk analyzer",
        "card_title": "TreeSize / WinDirStat 平替",
        "card_sub": "WizTree：直接读 MFT 3 秒扫完 1TB 硬盘，揪出 C 盘空间黑洞",
        "verdict": "WizTree 个人使用 100% 免费且提供免安装绿色便携版。它绕过慢速的 Windows 目录遍历，直接解析 NTFS 磁盘的 MFT 索引表，扫描速度比 WinDirStat 快 30–40 倍，是排查 C 盘空间暴涨的第一工具。",
        "compare_headers": ["对比维度", "WizTree 免费版（推荐）", "TreeSize Pro", "WinDirStat"],
        "compare_rows": [
            ["1TB SSD 扫描耗时", "约 2–5 秒（直读 NTFS MFT）", "约 15–30 秒", "约 60–180 秒（传统遍历）"],
            ["价格与授权", "个人使用永久免费（支持便携版）", "专业版约 $55 起", "开源免费"],
            ["可视化大文件定位", "彩色树状图 + 文件类型统计 + 顶级文件榜", "柱状图/树状图（完整版需付费）", "经典树状色块图"],
            ["搜索与按后缀筛选", "支持通配符/正则瞬时过滤（如 *.mp4）", "完整搜索需 Pro 版", "筛选功能较弱"],
            ["广告与捆绑", "零广告、零后台常驻", "无广告", "无广告"],
            ["绿色便携免安装", "官方直接提供 Portable ZIP", "仅限付费版或单独下载", "支持第三方便携版"],
        ],
        "steps": [
            ("下载 WizTree 便携版（Portable）", "访问 diskanalyzer.com 下载 Portable 版本，解压到 D 盘工具目录，右键「以管理员身份运行」（直读 MFT 需要管理员权限）。"),
            ("3 秒扫完 C 盘并切换到「文件视图」", "左上角选择 C: 盘点击「扫描」，等待 3 秒完成。先看上方目录树按占用降序排列，再点击顶部「文件视图」标签直接看全盘最大的 100 个单文件。"),
            ("通过底部彩色色块快速定位大目录", "点击底部面积最大的色块，上方目录树会自动高亮对应路径，常见元凶包括：微信/QQ 聊天缓存、休眠文件 hiberfil.sys、浏览器旧版本缓存、Steam 废弃着色器缓存与显卡旧驱动安装包。"),
            ("只删「明确可控」的文件，切忌盲删系统目录", "右键可选择「打开文件夹」核实后再删除；Windows、Program Files、System32 下不认识的文件绝对不要手动硬删。"),
        ],
        "tips": [
            "看到 C 盘根目录十几 GB 的 `hiberfil.sys` 别手动删！用管理员命令行执行 `powercfg -h off` 即可安全关闭休眠并瞬间释放十几个 GB。",
            "微信聊天记录（WeChat Files）占几十 GB 时，别直接删目录，在微信设置「文件管理」里把默认存储路径迁移到 D 盘即可。",
            "NVIDIA 显卡旧安装包常藏在 `C:\\ProgramData\\NVIDIA Corporation\\Downloader`，升级完驱动后可安全清理。",
        ],
        "faqs": [
            ("WizTree 为什么比系统自带和 WinDirStat 快这么多？", "传统工具需要向操作系统逐层请求每个文件夹的列表，遇到几十万个小文件就会卡死；WizTree 直接读取 NTFS 文件系统的主文件表（MFT）元数据，因此能在几秒内算清整块硬盘的占用。"),
            ("WizTree 可以直接清理系统垃圾吗？", "WizTree 的定位是「精准透视镜」而不是一键流氓清理管家。它让你清楚看到每个字节花在哪里，避免盲目一键清理误删重要工程文件或损坏系统注册表。"),
            ("WizTree 支持扫描网络驱动器或 U 盘（FAT32/exFAT）吗？", "支持。对于非 NTFS 格式的 U 盘或 SMB 网络共享盘，WizTree 会自动回退到标准快速目录扫描模式，依然能生成完整的树状色块图。"),
            ("发现 `pagefile.sys` 占了 16GB 可以删吗？", "不要删除。`pagefile.sys` 是 Windows 虚拟内存页面文件，强删会导致内存不足崩溃；如果 C 盘极度紧张，可在「系统高级设置 → 性能 → 虚拟内存」中将其迁移到 D 盘 SSD。"),
        ],
        "related": ["free-windows-search-alternative", "free-revo-uninstaller-alternative", "free-winrar-no-ads-alternative"],
    },
    {
        "slug": "free-revo-uninstaller-alternative",
        "category": "Windows 提速",
        "paid_name": "Revo Uninstaller Pro / 电脑管家",
        "free_name": "Geek Uninstaller",
        "free_url": "https://geekuninstaller.com/",
        "badge": "单文件 3MB · 深度扫残留 · 0 后台常驻",
        "title": "2026 免费替代 Revo Uninstaller Pro：Geek Uninstaller 3MB 单文件深度卸载清理 | Free Revo Uninstaller Alternative",
        "h1": "2026 告别流氓管家与付费卸载器：Geek Uninstaller 单文件深度卸载指南",
        "subtitle": "仅 3MB 绿色单文件，零后台常驻、零广告弹窗；卸载完软件自动深挖 AppData 残留文件夹与僵尸注册表项。",
        "meta_desc": "Windows 自带卸载总留一堆垃圾，Revo Uninstaller Pro 又要花钱买？实测 3MB 绿色单文件神器 Geek Uninstaller：强制删除顽固软件、深度清理注册表残留与 UWP 预装应用。",
        "keywords": "Revo Uninstaller 免费替代,Windows深度卸载工具,Geek Uninstaller 下载,清理卸载残留,free Revo Uninstaller alternative,portable uninstaller",
        "card_title": "Revo Uninstaller 免费平替",
        "card_sub": "Geek Uninstaller：3MB 单文件免安装，深度清理残留与顽固软件",
        "verdict": "大多数人装安全管家只是为了卸软件，结果管家本身比病毒还占内存。Geek Uninstaller 只有一个 3MB 的 exe，用完即关不留后台，卸载常规软件、顽固残骸与 Windows 商店预装应用一气呵成。",
        "compare_headers": ["对比维度", "Geek Uninstaller 免费版（推荐）", "Revo Uninstaller Pro", "Windows 自带应用卸载"],
        "compare_rows": [
            ["价格与体积", "免费 · 单个便携 exe（约 3MB）", "约 $24.95/年 · 需安装", "系统内置"],
            ["卸载后残留扫描", "自动深度扫描注册表 + AppData/ProgramData", "支持深度扫描 + 安装实时监控", "不扫残留，常留数 GB 缓存"],
            ["强制删除损坏程序", "支持（右键「强制删除」）", "支持", "不支持，常报错找不到卸载程序"],
            ["卸载微软商店应用", "支持（顶部菜单切换 Windows Store Apps）", "支持", "部分系统预装应用按钮呈灰色"],
            ["后台常驻与广告", "0 后台进程、0 弹窗", "无广告，但带监控服务", "无广告"],
            ["U 盘随身携带", "完美支持（解压即用）", "免费版便携受限", "不适用"],
        ],
        "steps": [
            ("从官网下载并解压单文件", "访问 geekuninstaller.com 下载 Free 版压缩包，解压出 `geek.exe` 放到常用工具文件夹，双击直接运行无需安装。"),
            ("常规卸载 + 自动深扫残留", "在列表中双击要卸载的软件（或在底部搜索框输入名称），等待软件自带卸载程序走完后，Geek 会自动弹出「正在扫描残留的文件夹、文件和注册表项」，核对路径无误后点击「完成」一键清除。"),
            ("用「强制删除」搞定顽固/损坏软件", "遇到卸载程序丢失或流氓软件拒绝卸载时，右键该条目选择「强制删除」，Geek 会直接清理关联目录与注册表入口。"),
            ("批量清理 Windows 预装 UWP 应用", "点击顶部菜单「查看 → Windows Store Apps」，即可看到系统自带的冗余预装应用并按需卸载（注意不要误删 Microsoft Store 与计算器等核心组件）。"),
        ],
        "tips": [
            "批量清理残留文件前，养成 3 秒习惯扫一眼列表路径，确认里面没有你的个人项目文档或游戏存档（部分游戏会把存档放在文档目录）。",
            "如果你需要“先监控安装过程、再一键 100% 还原”的重度测试功能，可以搭配开源的 Bulk Crap Uninstaller（BCUninstaller）。",
            "卸载完大型软件后，可以顺手用 WizTree 扫一眼 C 盘，确认没有漏网的大体积缓存包。",
        ],
        "faqs": [
            ("Geek Uninstaller 免费版和 Pro 版有什么区别？", "免费版已经包含所有核心刚需功能：常规卸载、深度残留清理、强制删除、商店应用管理与绿色免安装；Pro 版主要增加安装实时监控与批量多选卸载，普通用户用免费版完全够用。"),
            ("强制删除会不会把系统删崩？", "只要只对第三方应用程序（而不是微软驱动、VC++ 运行库、.NET 框架）使用强制删除，就不会影响系统稳定。切勿随意卸载名称含 `Microsoft Visual C++` 或显卡/芯片组驱动的条目。"),
            ("为什么有时候扫出的残留列表里东西很多？", "很多商业软件（如 Adobe、各类网盘、聊天软件）卸载时故意在 `AppData\\Local`、`ProgramData` 和注册表留下配置与日志，Geek 正是把这些被遗忘的垃圾一次性列出来让你确认清理。"),
            ("Geek Uninstaller 和 BCUninstaller 怎么选？", "追求极致轻巧（3MB 秒开、无学习成本）选 Geek Uninstaller；需要开源免费且一次性勾选卸载 20 个软件（如新机批量去预装）选 BCUninstaller。"),
        ],
        "related": ["free-treesize-disk-analyzer", "free-windows-search-alternative", "free-winrar-no-ads-alternative"],
    },
    {
        "slug": "free-loom-screen-recorder-alternative",
        "category": "影音录屏",
        "paid_name": "Loom Pro / Bandicam / 付费录屏",
        "free_name": "OBS Studio",
        "free_url": "https://obsproject.com/",
        "badge": "开源行业标杆 · 0 水印 · 不限时长 · 硬件加速",
        "title": "2026 免费替代 Loom Pro 与 Bandicam：OBS Studio 零水印 60fps 录屏全攻略 | Free Loom & Bandicam Alternative",
        "h1": "2026 告别 Loom 5 分钟限制与 Bandicam 水印：OBS Studio 永久免费高清录屏方案",
        "subtitle": "开源、零水印、不限录制时长，支持画中画摄像头、系统声+麦克风分轨降噪与 GPU 硬件加速，录 2 小时也不卡顿。",
        "meta_desc": "Loom 免费版限制 5 分钟、Bandicam 顶部自带大水印、国产录屏会员按月扣费？用开源行业标准 OBS Studio 5 分钟配好高清晰度低体积录屏参数，附降噪与防黑屏 FAQ。",
        "keywords": "Loom 免费替代,免费无水印录屏软件,OBS Studio 录屏设置,Bandicam 平替,free Loom alternative,free screen recorder no watermark",
        "card_title": "Loom / Bandicam 免费平替",
        "card_sub": "OBS Studio：无水印不限时长、硬件加速 60fps 与人声降噪配置",
        "verdict": "无论你是录教程、做产品演示、录网课还是录游戏，OBS Studio 都是全球公认的终极免费方案：无水印、无时长限制、完全本地离线保存不上传隐私，搭配硬件编码几乎不吃 CPU。",
        "compare_headers": ["对比维度", "OBS Studio（推荐）", "Loom 免费版", "Bandicam 免费版"],
        "compare_rows": [
            ["录制时长限制", "无任何限制（取决于硬盘空间）", "单条视频限 5 分钟（共限 25 条）", "单条限 10 分钟"],
            ["画面水印", "完全 0 水印", "无水印但带平台跳转页", "顶部强行叠加 Bandicam 大水印"],
            ["最高画质与帧率", "4K 60fps+ / 无损级自定义码率", "免费版限制 720p", "受限且输出体积偏大"],
            ["分轨录音与降噪", "原生支持多音轨 + RNNoise 免费 AI 降噪", "基础单轨", "基础双轨"],
            ["硬件加速编码", "支持 NVENC / AMD AMF / Intel QSV", "纯浏览器/云端转码", "支持硬件编码"],
            ["隐私与费用", "GPLv2 开源永久免费 · 100% 本地落盘", "升级 Business 约 $15/月", "买断约 $39.95 起"],
        ],
        "steps": [
            ("跑完首次向导：选择「仅优化录制」", "在 obsproject.com 安装后启动，自动配置向导选择「仅针对录制进行优化，我将不会推流」，OBS 会自动检测你的显卡并匹配最佳分辨率与帧率。"),
            ("把输出格式改为 MKV 并开启自动转 MP4", "进入「设置 → 输出 → 录像」，将录像格式设为 `mkv`（断电或死机也不会损坏已录视频），再在「高级 → 录像」勾选「自动封装为 mp4」，停止录制后 1 秒自动生成兼容剪映/PR 的 MP4。"),
            ("添加采集源与画中画摄像头", "底部「来源」点击 `+` 添加「显示器采集」（或「窗口采集」保护桌面隐私）；需要像 Loom 一样露脸讲解时，再点 `+` 添加「视频采集设备」拖到右下角。"),
            ("给麦克风开启免费 AI 降噪（RNNoise）", "在混音器麦克风右侧点击齿轮 →「滤镜」→ 添加「噪声抑制」，方法选 `RNNoise（质量更好）`，空调声和键盘敲击声瞬间消失。"),
        ],
        "tips": [
            "录教程建议码率控制选 `CQP`（恒定质量），CQ 级别设为 `20–22`：画面静止时极省空间，画面滚动时文字依然锐利不糊。",
            "想要像 Loom 一样录完立刻生成网页链接发给同事？用 OBS 录完直接把生成的 MP4 拖进 Wormhole，10 秒搞定且无 5 分钟限制。",
            "笔记本双显卡用户若遇到「显示器采集黑屏」，在采集源属性里将采集方式从「自动」改为「Windows 10 (1903 及以上)」即可秒解决。",
        ],
        "faqs": [
            ("OBS 录屏会不会很吃电脑配置？", "不会。只要在「设置 → 输出 → 视频编码器」里选择显卡硬件编码（NVIDIA 选 NVENC，AMD 选 AMF，核显选 QuickSync QSV），CPU 占用通常不到 5%，普通轻薄本也能流畅录 1080p 60fps。"),
            ("为什么强烈建议先录 MKV 再自动转 MP4？", "直接录 MP4 如果中途遇到蓝屏、断电或软件闪退，整个视频文件会因缺少文件尾索引而彻底无法播放；录 MKV 则随时可保底恢复，勾选自动封装后既安全又不耽误剪辑。"),
            ("OBS 能像 Loom 一样只录单个浏览器标签页而不暴露桌面吗？", "完全可以。添加来源时选择「窗口采集」并锁定特定浏览器或软件窗口，即使你中途切换微信或弹窗也不会被录进画面。"),
            ("录出来的视频体积偏大怎么快速压缩发微信？", "直接把 OBS 生成的 MP4 拖入同站推荐的开源工具 HandBrake，选 `Fast 1080p30` 预设一键转码，通常能把体积缩小 60%–80% 且肉眼几乎看不出画质损失。"),
        ],
        "related": ["free-video-compressor-handbrake", "free-wetransfer-10gb-alternative", "free-teamviewer-alternative-rustdesk"],
    },
    {
        "slug": "free-1password-alternative",
        "category": "隐私安全",
        "paid_name": "1Password / LastPass 付费版",
        "free_name": "Bitwarden",
        "free_url": "https://bitwarden.com/",
        "badge": "开源审计 · 零知识加密 · 全端无限设备同步",
        "title": "2026 免费替代 1Password 与 LastPass：Bitwarden 全平台开源密码管理器 | Free 1Password Alternative",
        "h1": "2026 免费替代 1Password / LastPass：Bitwarden 无限设备开源密码管理方案",
        "subtitle": "代码全开源且每年接受第三方安全审计，免费版直接支持手机+电脑+浏览器无限设备云同步，零知识端到端加密。",
        "meta_desc": "1Password 每年订阅几十美元、LastPass 免费版限制单端且屡次泄露？实测开源零知识密码管理器 Bitwarden：无限设备同步、一键迁移导入与 Passkey 通行密钥配置指南。",
        "keywords": "1Password 免费替代,免费开源密码管理器,Bitwarden 教程,LastPass 迁移,free 1Password alternative,Bitwarden vs 1Password",
        "card_title": "1Password / LastPass 平替",
        "card_sub": "Bitwarden：开源零知识加密，免费版无限设备云同步与自动填充",
        "verdict": "Bitwarden 是目前极少数在免费版就开放「无限密码条目 + 无限设备跨平台同步 + Passkey 通行密钥存储」的开源密码管理器。对 95% 个人用户而言，免费版已经完全够用；哪怕需要内置 TOTP 验证码，高级版也仅 $10/年（约为 1Password 的 1/4）。",
        "compare_headers": ["对比维度", "Bitwarden 免费版（推荐）", "1Password 个人版", "LastPass 免费版"],
        "compare_rows": [
            ["年度费用", "永久免费（高级版仅 $10/年）", "约 $35.88/年（无免费版）", "免费版仅限单类设备（Pro $36/年）"],
            ["多设备同步", "电脑 + 手机 + 浏览器无限同步", "无限同步（需付费）", "免费版禁止电脑与手机同时同步"],
            ["开源与安全审计", "100% 开源 + 每年独立安全审计", "闭源商业软件（有审计）", "闭源（历史发生多次严重数据泄露）"],
            ["零知识端到端加密", "支持（PBKDF2 / Argon2id + AES-256）", "支持（含 Secret Key）", "部分元数据历史未加密"],
            ["Passkey 通行密钥", "免费版原生支持存储与自动填充", "付费版支持", "支持较慢"],
            ["自托管（Self-Host）", "支持 Vaultwarden 轻量私有部署", "不支持", "不支持"],
        ],
        "steps": [
            ("注册账号并设置唯一高强度「主密码」", "访问 bitwarden.com 创建账号，设置一句只有你记得的 4–5 词长短语作为主密码（切记手写备份在安全处，因为零知识架构下官方也无法帮你找回主密码）。"),
            ("安装浏览器扩展与手机 App", "在 Chrome/Edge/Brave/Firefox 安装 Bitwarden 扩展，并在 iOS/Android 开启系统级「自动填充密码」服务。"),
            ("从 Chrome / 1Password / LastPass 一键导入", "在旧浏览器或旧管理器导出 CSV/JSON 后，登录 Bitwarden 网页版 →「工具 → 导入数据」，选择对应来源 10 秒完成迁移，导入后务必彻底删除本地明文 CSV 文件。"),
            ("开启双重验证（2FA）并改用随机强密码", "在账号安全设置中绑定免费的 Authenticator App（如 Ente Auth / Aegis），以后注册新网站全部用 Bitwarden 生成 16–20 位随机密码，彻底告别「一套密码走天下」。"),
        ],
        "tips": [
            "一定要把主密码和 2FA 恢复码写在纸质卡片上存放在家里安全位置，防止意外遗忘导致整个密码库永久锁死。",
            "导入完成后，记得关闭浏览器自带的「提示保存密码」，避免双弹窗打架，同时降低浏览器明文/弱保护暴露面。",
            "进阶极客玩家可在自家 NAS 或 VPS 用 Docker 部署开源兼容服务端 Vaultwarden，零月租解锁全部高级功能。",
        ],
        "faqs": [
            ("Bitwarden 免费版真的不限制保存密码的数量和设备数量吗？", "是的。Bitwarden 官方承诺免费个人版永久不限制密码条目数量，也支持在 Windows、macOS、Linux、iOS、Android 和所有主流浏览器之间无限同步。"),
            ("如果 Bitwarden 服务器被黑客攻破，我的密码会泄露吗？", "你的密码库是在你本机使用主密码加密后才上传密文的，服务器从未接触过你的主密码。只要你的主密码足够长（推荐 14 位以上随机短语）并启用了 Argon2id 密钥派生，攻击者拿到密文也极难暴力破解。"),
            ("从 1Password 或 Chrome 迁移到 Bitwarden 麻烦吗？", "非常快，全程不到 3 分钟。Bitwarden 原生内置了几十种常见密码管理器与浏览器的导入模板，导出文件后直接上传即可保留网址、用户名、密码和备注。"),
            ("免费版没有内置 2FA 验证码生成怎么办？", "安全最佳实践本来就建议把「密码」和「2FA 验证码」分开存放。你可以用 Bitwarden 免费版存密码，搭配开源免费的 Ente Auth 或 Aegis 存 2FA 动态码，反而更安全。"),
        ],
        "related": ["free-winrar-no-ads-alternative", "free-wetransfer-10gb-alternative", "free-teamviewer-alternative-rustdesk"],
    },
    {
        "slug": "free-winrar-no-ads-alternative",
        "category": "装机必备",
        "paid_name": "WinRAR 弹窗 / 2345好压",
        "free_name": "7-Zip",
        "free_url": "https://www.7-zip.org/",
        "badge": "开源零广告 · 1.5MB 极速 · 超高压缩率",
        "title": "2026 免费替代 WinRAR 与流氓压缩软件：7-Zip 零广告高压缩率神器 | Free WinRAR Alternative No Ads",
        "h1": "2026 彻底告别 WinRAR 购买弹窗与流氓压缩：7-Zip 开源零广告平替指南",
        "subtitle": "仅 1.5MB 体积、开源免费可商用、零广告零捆绑；通吃 ZIP/RAR/7Z/TAR/ISO 解压，且 7z 格式压缩率远超常规 ZIP。",
        "meta_desc": "受够了 WinRAR 每次打开的 40 天试用弹窗，或是国产免费压缩软件的桌面广告和捆绑安装？换上开源神器 7-Zip：1.5MB 极速解压、AES-256 加密打包，附中文设置与右键精简教程。",
        "keywords": "WinRAR 免费替代,无广告解压软件,7-Zip 官网下载,告别好压广告,free WinRAR alternative,no ads archive manager",
        "card_title": "WinRAR / 弹窗压缩平替",
        "card_sub": "7-Zip：1.5MB 开源零广告、通吃 RAR/ZIP/7Z 与 AES-256 加密",
        "verdict": "装机第一天就该装 7-Zip。它体积不到 2MB、开源且允许个人与企业免费商用，没有一行广告代码，解压 RAR/ZIP/7Z/ISO 飞快，配合层叠右键菜单既干净又顺手。",
        "compare_headers": ["对比维度", "7-Zip（推荐）", "WinRAR 未付费版", "常见国产免费压缩"],
        "compare_rows": [
            ["广告与弹窗", "0 广告、0 弹窗、0 捆绑", "每次打开弹出购买许可提示窗", "频繁右下角新闻弹窗 + 捆绑装软件"],
            ["开源与商用授权", "LGPL 开源 · 个人/企业永久免费", "闭源共享软件（商用需付费约 $29）", "闭源免费但靠广告变现"],
            ["压缩率表现", "7z (LZMA2) 比 ZIP 平均多省 30%–50%", "RAR5 压缩率优秀", "常规 ZIP/7Z"],
            ["支持解压格式", "RAR/ZIP/7Z/TAR/GZ/XZ/ISO/DMG 等 30+ 种", "全格式支持（独有 RAR 创建）", "常见格式支持"],
            ["安全加密", "支持 AES-256 + 文件名加密", "支持 AES-256", "部分存在暗改后缀与云上传风险"],
            ["安装包体积", "约 1.5MB（毫秒启动）", "约 3.5MB", "常达 50–100MB+"],
        ],
        "steps": [
            ("认准官方域名下载 64 位版本", "直接访问 www.7-zip.org，点击最顶部 `64-bit x64` 下载（切勿在第三方高速下载器站点下载，避免被套壳）。"),
            ("一键关联全部常见压缩格式", "以管理员身份打开 7-Zip File Manager → 菜单「工具 → 选项 → 系统」，点击 `+` 号一键关联 `.zip`、`.rar`、`.7z`、`.tar`、`.gz`、`.iso` 等所有后缀。"),
            ("精简右键菜单只留 3 个高频项", "在同一设置窗切到「7-Zip」标签，勾选「层叠右键菜单」，下方只保留「提取到当前位置」「提取到 *\\」「添加到压缩包...」，右键瞬间清爽不冗长。"),
            ("用 AES-256 加密敏感压缩包", "打包机密资料时选择格式 `7z`，右侧输入密码并勾选「加密文件名」，这样别人连压缩包里有哪些文件名都看不到。"),
        ],
        "tips": [
            "7-Zip 可以完美「解压」所有 RAR / RAR5 压缩包；日常发给别人时直接打包成 `.zip`（全系统免装软件都能开）或 `.7z`（体积最小），完全不需要再创建专有 RAR 格式。",
            "如果觉得 7-Zip 默认图标偏复古，可以使用同源开源美化分支 NanaZip（微软商店免费下载），完美适配 Windows 11 新版右键菜单与深色模式。",
            "遇到分卷压缩包（如 `.001`、`.part1.rar`），只需右键第一个分卷点「提取到当前位置」，7-Zip 会自动合并所有分卷。",
        ],
        "faqs": [
            ("7-Zip 能解压别人发给我的 .rar 文件吗？", "完全可以，包括最新的 RAR5 格式都能无损解压。7-Zip 只是不能「新建」.rar 格式（因为 RAR 压缩算法闭源），新建时选 .zip 或 .7z 即可。"),
            ("公司办公电脑装 7-Zip 会有版权律师函风险吗？", "不会。7-Zip 采用 GNU LGPL 等开源协议，官方明确写明可以在任何计算机上（包括商业组织与公司电脑）完全免费使用，无需注册或付费。"),
            ("Windows 11 右键看不到 7-Zip 怎么办？", "Windows 11 默认折叠了经典右键菜单，点击「显示更多选项」（或按 Shift + 右键）即可看到；想要原生出现在一级右键菜单，推荐装基于 7-Zip 的开源衍生版 NanaZip。"),
            ("为什么我搜 7-Zip 会搜到很多带广告的中文站？", "因为 7-Zip 太受欢迎，不少国内山寨站买关键词套壳塞广告。请务必认准唯一官网 `https://www.7-zip.org/`，正版安装包仅 1.5MB 左右，安装过程 2 秒完成且绝无任何勾选推广。"),
        ],
        "related": ["free-revo-uninstaller-alternative", "free-treesize-disk-analyzer", "free-1password-alternative"],
    },
    {
        "slug": "free-teamviewer-alternative-rustdesk",
        "category": "远程控制",
        "paid_name": "TeamViewer / AnyDesk / 向日葵限速",
        "free_name": "RustDesk",
        "free_url": "https://rustdesk.com/",
        "badge": "Rust 开源 · 不误判商用 · 可自建私有中继",
        "title": "2026 免费替代 TeamViewer 与向日葵：RustDesk 开源高清远程桌面指南 | Free TeamViewer Alternative",
        "h1": "2026 告别 TeamViewer 误判商用与向日葵限速：RustDesk 开源免费远程控制方案",
        "subtitle": "用 Rust 编写的开源远程桌面神器，个人使用不弹 5 分钟断连，既可开箱即用，更支持 10 分钟自建私有中继跑满宽带画质。",
        "meta_desc": "TeamViewer 动不动判定商业用途 5 分钟断线？向日葵/ToDesk 免费版限速 300KB 且画质发糊？实测开源远程桌面 RustDesk：跨平台免安装、端到端加密与自建中继实战。",
        "keywords": "TeamViewer 免费替代,向日葵平替,RustDesk 教程,开源远程桌面,free TeamViewer alternative,RustDesk self-host",
        "card_title": "TeamViewer / 向日葵平替",
        "card_sub": "RustDesk：Rust 开源远控、不误判商用、支持自建高速中继",
        "verdict": "TeamViewer 误判商用封号、国产远控逐步收紧免费帧率与连接次数后，开源的 RustDesk 成了技术人与远程办公的首选：开箱即用、支持 Win/macOS/Linux/Android/iOS，且随时可切到自己的便宜 VPS 自建中继彻底掌控数据与带宽。",
        "compare_headers": ["对比维度", "RustDesk（推荐）", "TeamViewer 免费版", "向日葵 / ToDesk 免费版"],
        "compare_rows": [
            ["误判商用与断连", "开源无商用检测弹窗", "高频误判商用并 5 分钟强制断连", "逐步限制免费时长、清晰度或连接次数"],
            ["开源与隐私可控", "100% 开源（AGPL-3.0）· 支持自建服务器", "完全闭源云中转", "闭源云中转且需实名账号"],
            ["画面清晰度与帧率", "支持 1080p/4K 60fps + 硬件编解码", "免费版正常，但随时可能被限", "免费版通常限制 30fps 与低码率"],
            ["内网直连（IP 直连）", "支持局域网 IP 直连零延迟", "默认需配置且受限", "多依赖公网账号中转"],
            ["免安装便携运行", "Windows 下载单 exe 双击即用", "提供 QuickSupport", "通常需安装并常驻后台服务"],
            ["全平台覆盖", "Win / macOS / Linux / iOS / Android", "全平台", "全平台"],
        ],
        "steps": [
            ("从 GitHub Releases 下载官方最新版", "访问 rustdesk.com 点击 Download（跳转官方 GitHub Releases），选择对应系统安装包或 Windows 单文件版。"),
            ("开箱即用：输入对方 ID 与一次性密码", "无需注册账号，两端打开后在「控制远程桌面」输入对方 9 位 ID 与密码即可连接；自己长期无人值守的电脑可在设置中配置「固定密码」。"),
            ("同局域网开启「允许 IP 直接访问」", "在公司或家里同一内网远控另一台机器时，在「安全」里勾选「允许 IP 直接访问」，直接输入内网 IP（如 192.168.1.20）即可享 0 延迟满帧体验。"),
            ("进阶：自建私有中继彻底告别高峰卡顿", "手头有任意一台轻量云服务器（1 核 1G 即可），用官方 Docker Compose 两条命令跑起 `hbbs` + `hbbr`，在客户端填入你的服务器 IP 与 Key，即可独占满速加密通道。"),
        ],
        "tips": [
            "RustDesk 公共中继服务器高峰期偶有延迟，如果你每天高频远控办公，花几十元/年的最基础云主机自建中继，流畅度会直接碾压千元级商业远控会员。",
            "无人值守的被控电脑建议安装为系统服务，这样电脑重启停留在 Windows 登录锁屏界面时也能直接连上输密码解锁。",
            "切勿把被控端的固定密码设得过于简单，建议在安全设置里开启「仅使用固定密码」并搭配 12 位以上复杂密码。",
        ],
        "faqs": [
            ("RustDesk 个人免费使用会像 TeamViewer 一样突然封禁吗？", "不会。RustDesk 核心客户端与开源中继服务端代码完全公开，没有商业用途侦测和 5 分钟踢出机制。"),
            ("不懂服务器自建，直接用 RustDesk 官方免费版能连吗？", "完全可以。客户端内置官方免费公共中继服务器，下载打开就能直接互连；只有在跨运营商高峰期觉得卡顿时，才需要考虑自建中继或开启局域网直连。"),
            ("RustDesk 支持手机控制电脑、或者电脑控制安卓手机吗？", "都支持。安卓手机安装 RustDesk 并开启无障碍权限后，即可实现电脑远程操作手机屏幕；手机端也可以流畅远控 Windows/macOS 电脑。"),
            ("RustDesk 传输剪贴板和文件安全吗？", "安全。RustDesk 默认采用基于 NaCl 的端到端加密，传输画面、键鼠指令与文件均经过加密，自建服务器时更能确保所有流量不经过任何第三方中转。"),
        ],
        "related": ["free-airdrop-windows-android", "free-1password-alternative", "free-loom-screen-recorder-alternative"],
    },
    {
        "slug": "free-microsoft-office-alternative",
        "category": "文档办公",
        "paid_name": "Microsoft 365 / WPS 会员",
        "free_name": "LibreOffice & ONLYOFFICE",
        "free_url": "https://www.libreoffice.org/",
        "badge": "开源离线套件 · 0 广告 · 完美读写 DOCX/XLSX",
        "title": "2026 免费替代 Microsoft Office 与 WPS：LibreOffice vs ONLYOFFICE 深度对比 | Free Microsoft Office Alternative",
        "h1": "2026 告别 Microsoft 365 续费与 WPS 广告：LibreOffice 与 ONLYOFFICE 免费方案",
        "subtitle": "两款全球顶级开源办公套件深度对比：纯本地断网重度文档选 LibreOffice，追求与 Word/Excel 排版 99% 还原选 ONLYOFFICE。",
        "meta_desc": "Microsoft 365 每年几百元、WPS 广告多且云空间告急？实测两款 100% 免费无广告开源办公套件 LibreOffice 与 ONLYOFFICE Desktop Editors，附排版兼容避坑指南。",
        "keywords": "Microsoft Office 免费替代,WPS 无广告替代,LibreOffice 下载,ONLYOFFICE 对比,free Microsoft Office alternative,open source office suite",
        "card_title": "Microsoft Office / WPS 平替",
        "card_sub": "LibreOffice & ONLYOFFICE：零广告离线读写 Word/Excel/PPT",
        "verdict": "没有必要为了日常看文档、改表格和写报告每年交几百块订阅费。追求极致格式兼容（直接读写 DOCX/XLSX/PPTX 不跑版）选开源的 ONLYOFFICE Desktop；需要强大数据处理、离线批量 PDF 导出和轻量老电脑兼容选 LibreOffice。",
        "compare_headers": ["对比维度", "ONLYOFFICE Desktop（格式兼容王）", "LibreOffice（全能老牌开源）", "Microsoft 365 / WPS 会员"],
        "compare_rows": [
            ["价格与广告", "开源免费 · 0 广告 0 弹窗", "开源免费 · 0 广告 0 弹窗", "¥398/年 或 ¥148+/年（WPS 免费版多广告）"],
            ["DOCX/XLSX/PPTX 排版还原", "原生 OOXML 核心，还原度约 95%–99%", "兼容良好，复杂公文偶有微小行距差", "原生标准 100%"],
            ["界面上手难度", "几乎 1:1 复刻现代 Ribbon 界面，零学习成本", "经典菜单/可切换选项卡界面", "熟悉但弹窗与云推送多"],
            ["纯离线本地隐私", "100% 本地运行，无需登录账号", "100% 本地运行，支持命令行无头批处理", "强推云盘同步与账号登录"],
            ["PDF 导出与编辑", "支持直接导出 PDF 与基础 PDF 表单填写", "原生导出高质量 PDF + Draw 改图", "部分 PDF 转换需额外会员"],
            ["系统支持", "Win / macOS / Linux", "Win / macOS / Linux", "Win / macOS（无原生 Linux 版）"],
        ],
        "steps": [
            ("按场景二选一（或按需双装）", "经常和客户互发复杂排版 Word/PPT 合同，优先装 onlyoffice.com 的免费 Desktop Editors；偏重本地写作、大表格计算或命令行转格式，装 libreoffice.org。"),
            ("把默认保存格式设为现代 Office 格式", "在 LibreOffice 中进入「工具 → 选项 → 加载/保存 → 常规」，将文字、电子表格、演示文稿默认保存分别设为 `.docx`、`.xlsx`、`.pptx`，发给微软 Office 用户零障碍。"),
            ("开启「选项卡」界面（LibreOffice 用户）", "在 LibreOffice 菜单点击「视图 → 用户界面 → 选项卡式」，即可切换为与微软 Office 几乎一致的顶部工具栏布局。"),
            ("搭配免费字体与 PDF24 形成完整办公闭环", "对外正式发合同或简历时，统一在软件内直接「导出为 PDF」，确保对方无论用什么系统打开都不会出现字体缺失跑版。"),
        ],
        "tips": [
            "导致跨软件打开 Word 跑版的头号元凶往往不是软件本身，而是缺字体（如仿宋、楷体、微软雅黑）：在 Windows 下两者都能直接调用系统字体，Linux/macOS 用户只需补装思源黑体/宋体即可解决。",
            "如果你只是偶尔打开看一眼或做 CSV 清洗，甚至不用装客户端，可直接用浏览器离线工具快速处理。",
            "LibreOffice 支持 `soffice --headless --convert-to pdf *.docx` 命令行静默批量转 PDF，极客和运营人员效率神器。",
        ],
        "faqs": [
            ("ONLYOFFICE 和 LibreOffice 真的完全免费没有广告吗？", "是的。两款桌面客户端均为开源项目，完全免费、没有内置广告、不限制功能，也绝不会强迫你注册账号或购买云盘会员。"),
            ("用它们打开别人发来的复杂 Excel 表格，公式会错吗？", "常见的 SUM、VLOOKUP、XLOOKUP、IF、数据透视表在两款软件中都兼容良好；仅包含极复杂微软专有 VBA 宏脚本的财务模板建议继续在原环境运行。"),
            ("我应该把 WPS 彻底卸载换成这两款吗？", "如果你受够了 WPS 会员收费提示、云空间已满提醒和广告弹窗，完全可以用 ONLYOFFICE Desktop（负责日常读写）+ PDF24 Creator（负责 PDF 全套处理）彻底平替，干净省心。"),
            ("它们支持中文界面和中文拼写检查吗？", "完全支持。安装时直接选择简体中文界面，菜单、快捷键和标点排版都符合国内办公习惯。"),
        ],
        "related": ["free-adobe-acrobat-alternative", "free-revo-uninstaller-alternative", "free-treesize-disk-analyzer"],
    },
    {
        "slug": "free-windows-search-alternative",
        "category": "Windows 提速",
        "paid_name": "Windows 原生搜索 / Listary Pro",
        "free_name": "Everything",
        "free_url": "https://www.voidtools.com/",
        "badge": "0.01 秒出结果 · 仅占 20MB 内存 · 零索引卡顿",
        "title": "2026 免费替代 Windows 慢速搜索：Everything 毫秒级全盘搜文件指南 | Best Free Windows Search Alternative",
        "h1": "2026 告别 Windows 龟速搜索：Everything 0.01 秒搜遍百万文件的终极效率指南",
        "subtitle": "还在等资源管理器绿色进度条慢慢爬？免费神器 Everything 直读 NTFS 索引，敲一个字瞬间出结果，内存占用不到 30MB。",
        "meta_desc": "Windows 10/11 自带搜索慢如蜗牛还夹带网页广告？实测装机必装免费神器 Everything：0.01 秒检索全盘百万文件、实用筛选语法（ext:/size:/dm:）与快捷键配置教程。",
        "keywords": "Windows搜索太慢怎么办,Everything 下载教程,替代Windows自带搜索,Listary 免费替代,free Windows search alternative,voidtools Everything",
        "card_title": "Windows 龟速搜索平替",
        "card_sub": "Everything：0.01 秒全盘瞬时检索，实用高级搜索语法速查",
        "verdict": "Everything 是 Windows 历史上口碑最高的免费工具之一。它不扫描文件内容、不拖慢硬盘寿命，仅靠解析 NTFS 文件名索引就能在 10 毫秒内从 100 万个文件里精准捞出你要找的文档。",
        "compare_headers": ["对比维度", "Everything（推荐）", "Windows 自带搜索", "Listary Pro"],
        "compare_rows": [
            ["全盘检索速度", "0.01 秒实时边敲边出结果", "数秒至数分钟（常转圈卡死）", "极快（底层思路类似）"],
            ["价格与广告", "永久免费 · 0 广告", "免费但常夹带 Bing 网页推广", "免费版可用，Pro 约 $19.95"],
            ["硬盘与 CPU 占用", "极低（索引建好后近乎 0% CPU）", "Windows Search 索引服务常狂吃磁盘", "较低"],
            ["高级语法筛选", "原生支持 ext:/size:/dm:/regex: 等", "语法晦涩且响应慢", "主打文件弹窗快速跳转"],
            ["便携免安装", "官方提供 Portable ZIP 版", "系统内置", "支持便携版"],
            ["实时监控文件变动", "毫秒级同步新增/改名/删除", "经常搜不到刚下载的新文件", "实时同步"],
        ],
        "steps": [
            ("下载安装 64 位版本并勾选「Everything 服务」", "访问 voidtools.com 下载 64-bit 安装版；安装向导中保留「安装 Everything 服务」勾选，这样日常开机自启不会弹出 UAC 管理员确认窗。"),
            ("绑定一个顺手的全局呼出快捷键", "打开「工具 → 选项 → 快捷键」，把「显示窗口快捷键」设为 `Alt + Space` 或 `Ctrl + Alt + F`，以后无论在哪个软件里一按即呼出。"),
            ("掌握 4 条神级搜索语法，效率翻 10 倍", "输入 `报告 ext:pdf;docx` 只搜 PDF 和 Word；输入 `size:>500mb` 一秒揪出全盘大文件；输入 `dm:today` 只看今天修改过的文件；输入 `D:\\项目\\ 合同` 限定在指定文件夹内搜。"),
            ("需要搜 Word/TXT 内部正文时用 content: 组合", "Everything 默认只搜文件名所以极快；想搜文档里的某句话时，先用路径和后缀缩小范围，再加 `content:关键词`（例如 `D:\\工作\\ ext:txt content:报价`）。"),
        ],
        "tips": [
            "如果只装了 Everything 后不再依赖系统慢搜索，可以保持默认，切勿盲目暴力禁用系统全部搜索服务以免影响开始菜单输入。",
            "Everything 1.5 Alpha（官网论坛可下）已原生支持深色模式、属性列索引（如视频时长/图片分辨率）与更快的内容检索，喜欢深色界面的强烈推荐一试。",
            "搜到文件后直接按 `Ctrl + Shift + C` 可一键复制完整文件路径，发脚本或粘到命令行超级方便。",
        ],
        "faqs": [
            ("Everything 一直开在后台会拖慢电脑或损耗 SSD 寿命吗？", "完全不会。Everything 只是监听 NTFS 的 USN 日志变动，平时几乎不产生磁盘写入，CPU 占用接近 0%，内存通常仅占 20–40MB。"),
            ("为什么 Everything 搜不到我 U 盘里的文件？", "U 盘常见格式是 FAT32 或 exFAT，不是 NTFS。只需在「工具 → 选项 → 文件夹」里手动点击「添加」把 U 盘盘符加进去，即可同样实现秒搜。"),
            ("Everything 能搜索 PDF 或 Word 里面的文字内容吗？", "支持，使用 `content:要搜的词` 语法即可。不过为了避免全盘扫正文变慢，务必先在前面加上目录或后缀过滤条件（如 `ext:docx dm:thisweek content:预算`）。"),
            ("Everything 官网下载安全吗？", "绝对安全。Everything 由开发者 David Carpenter 长期维护，唯一官网是 `https://www.voidtools.com/`，安装包不到 2MB，无任何广告或联网遥测。"),
        ],
        "related": ["free-treesize-disk-analyzer", "free-revo-uninstaller-alternative", "free-microsoft-office-alternative"],
    },
    {
        "slug": "free-video-compressor-handbrake",
        "category": "影音压缩",
        "paid_name": "付费格式转换器 / Media Encoder",
        "free_name": "HandBrake",
        "free_url": "https://handbrake.fr/",
        "badge": "开源无水印 · 体积直降 70% · 批量队列转码",
        "title": "2026 免费视频压缩与格式转换神器：HandBrake 零水印高画质压缩参数 | Free Video Compressor HandBrake",
        "h1": "2026 告别收费格式转换器与水印：HandBrake 开源视频压缩与批量转码实操",
        "subtitle": "手机拍的 4K 视频动辄 1GB 发不出去？开源免费神器 HandBrake 保持肉眼几乎无损画质，体积直降 60%–80%，支持显卡加速批量压制。",
        "meta_desc": "还在用带广告的格式工厂或按月收费的在线视频压缩网站？实测开源视频转码神器 HandBrake：100% 本地离线零水印、精准 RF 画质参数与批量队列压缩教程。",
        "keywords": "免费视频压缩软件,HandBrake 教程,无水印格式转换器,视频变小不模糊,free video compressor no watermark,HandBrake settings",
        "card_title": "付费视频压缩/转换平替",
        "card_sub": "HandBrake：开源零水印、肉眼无损直降 70% 体积与批量队列",
        "verdict": "无论你是要把手机 4K 视频压小发微信/邮件、把 MKV/MOV 转为通用 MP4，还是批量压缩网课录屏省硬盘空间，开源的 HandBrake 都是桌面端最稳、最干净、压制效率最高的免费工具。",
        "compare_headers": ["对比维度", "HandBrake（推荐）", "在线免费视频压缩站", "商业付费格式转换器"],
        "compare_rows": [
            ["文件大小与数量限制", "无任何限制，支持整个文件夹批量队列", "通常限 100MB–500MB 且排队", "免费试用仅转前 3 分钟或加水印"],
            ["水印与广告", "GPLv2 开源 · 0 水印 0 广告", "常见广告与限速", "诱导付费订阅（约 $30–$60/年）"],
            ["隐私与速度", "100% 本地 CPU/GPU 运算，免上传等待", "需上传私密视频到陌生服务器", "本地运行但常带弹窗"],
            ["画质与体积平衡", "x264/x265/AV1 精准 RF 控制，压缩比极高", "黑盒压制，常出现马赛克", "预设封装（底层其实也多用 FFmpeg）"],
            ["硬件加速", "支持 NVENC / AMD VCE / Intel QSV / Apple VideoToolbox", "无", "支持"],
            ["平台支持", "Win / macOS / Linux", "Web", "Win / macOS"],
        ],
        "steps": [
            ("拖入单个视频或整个文件夹", "在 handbrake.fr 下载安装，启动后直接把要压缩的 MP4/MOV/MKV 拖进窗口；需要批量压制几十个视频时，点击左上角「打开源 → 文件夹」。"),
            ("选对「预设」：90% 场景直接一步到位", "右上角「预设」选择 `Fast 1080p30`（发微信/上传教程最省心）或 `HQ 1080p30 Surround`（追求更高画质）；想要上传网页秒开播放，记得在「摘要」勾选「Web 优化」。"),
            ("微调 RF 画质滑块（核心秘诀）", "切到「视频」标签：编码器选 `H.264 (x264)`（兼容性最好）或 `H.265 (x265)`（体积更小 30%）；恒定质量 `RF` 设为 `22–24`（数字越小画质越好体积越大，23 通常是体积与清晰度的黄金甜点）。"),
            ("批量加入队列一键挂机完成", "选择底部保存路径，点击「添加到队列 → 全部添加」（批量时），再点顶部绿色「开始编码」即可自动按顺序压完所有视频。"),
        ],
        "tips": [
            "同等体积下，CPU 软件编码（x264 / x265）画质明显优于显卡硬件编码（NVENC/AMF）；如果你不赶时间、追求最小体积+最清晰文字，优先选 `x264`；如果赶时间压 2 小时大视频，再选显卡硬件编码。",
            "压缩屏幕录制教程（如 OBS 录屏）时，把帧率改为「与源相同」并勾选「可变帧率」，静态 PPT 画面几乎不占码率，体积可直降 80%。",
            "音频标签里将码率设为 `128 kbps AAC` 对人声教程和日常视频已经完全足够，能再省下不少空间。",
        ],
        "faqs": [
            ("HandBrake 压完的视频为什么体积反而变大了？", "通常是因为原视频本身已经被平台高度压缩过（码率极低），而你在 HandBrake 里把 RF 设得太低（如 RF 18 追求极高画质）。把 RF 调高到 24–26，或换用 H.265 编码即可明显缩小体积。"),
            ("H.264 和 H.265（HEVC）应该选哪个？", "发给客户、传老旧播放器或插入 PPT 演示时，首选 `H.264`（几乎 100% 设备秒开不黑屏）；自己本地归档省硬盘或传现代手机/B站/YouTube 时，选 `H.265` 可额外再省 30% 空间。"),
            ("HandBrake 支持给视频压入硬字幕（外挂 SRT 烧录进画面）吗？", "完全支持。切到「字幕」标签 →「导入字幕」选中 `.srt` 或 `.ass` 文件，勾选「烧录（Burn In）」即可在压缩的同时把字幕永久嵌进画面。"),
            ("HandBrake 和 FFmpeg 命令行有什么关系？", "HandBrake 底层集成了 FFmpeg 与 x264/x265 等开源编解码引擎，但把复杂的命令行参数做成了直观的图形界面和科学预设，零基础新手 1 分钟就能上手。"),
        ],
        "related": ["free-loom-screen-recorder-alternative", "free-wetransfer-10gb-alternative", "free-airdrop-windows-android"],
    },
]

PAGE_BY_SLUG = {p["slug"]: p for p in PAGES}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_page(page: dict[str, Any]) -> str:
    canonical = f"{BASE_URL}/{page['slug']}.html"
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in page["faqs"]
        ],
    }
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": 1,
                "name": "2026 免费无广告神器清单",
                "item": f"{BASE_URL}/",
            },
            {
                "@type": "ListItem",
                "position": 2,
                "name": page["card_title"],
                "item": canonical,
            },
        ],
    }

    th_html = "".join(f"<th>{esc(h)}</th>" for h in page["compare_headers"])
    tr_html = []
    for row in page["compare_rows"]:
        cells = []
        for idx, val in enumerate(row):
            if idx == 0:
                cells.append(f"<td class=\"dim-col\">{esc(val)}</td>")
            elif idx == 1:
                cells.append(f"<td class=\"win-col\">✓ {esc(val)}</td>")
            else:
                cells.append(f"<td>{esc(val)}</td>")
        tr_html.append(f"<tr>{''.join(cells)}</tr>")

    steps_html = []
    for idx, (stitle, sbody) in enumerate(page["steps"], start=1):
        steps_html.append(
            f'<div class="step-card">'
            f'<div class="step-num">STEP {idx:02d}</div>'
            f'<h3>{esc(stitle)}</h3>'
            f'<p>{esc(sbody)}</p>'
            f'</div>'
        )

    tips_html = "".join(f"<li>{esc(t)}</li>" for t in page["tips"])

    faqs_html = []
    for idx, (q, a) in enumerate(page["faqs"]):
        open_attr = " open" if idx == 0 else ""
        faqs_html.append(
            f'<details class="faq-item"{open_attr}>'
            f'<summary>{esc(q)}</summary>'
            f'<p>{esc(a)}</p>'
            f'</details>'
        )

    related_html = []
    for rslug in page["related"]:
        rp = PAGE_BY_SLUG[rslug]
        related_html.append(
            f'<a class="rel-card" href="./{rp["slug"]}.html">'
            f'<span class="rel-cat">{esc(rp["category"])}</span>'
            f'<strong>{esc(rp["card_title"])}</strong>'
            f'<span>{esc(rp["card_sub"])}</span>'
            f'</a>'
        )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["meta_desc"])}">
<meta name="keywords" content="{esc(page["keywords"])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="2026 Free No-Ads Tools">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["meta_desc"])}">
<meta property="og:url" content="{esc(canonical)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(page["title"])}">
<meta name="twitter:description" content="{esc(page["meta_desc"])}">
<script type="application/ld+json">
{json.dumps(faq_ld, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(breadcrumb_ld, ensure_ascii=False, indent=2)}
</script>
<style>
:root {{
  --bg: #0b101b;
  --surface: #131b2c;
  --surface2: #19243a;
  --line: #253452;
  --txt: #e9effa;
  --dim: #95a7c4;
  --mint: #34d399;
  --blue: #60a5fa;
  --amber: #fbbf24;
  --radius: 14px;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--txt);
  font: 15px/1.7 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Roboto, sans-serif;
}}
a {{ color: var(--mint); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.topbar {{
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(11,16,27,.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}}
.topbar-inner {{
  max-width: 1020px;
  margin: 0 auto;
  padding: 12px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}}
.brand {{ font-weight: 700; color: var(--txt); font-size: 14px; }}
.brand span {{ color: var(--mint); }}
.nav-links {{ display: flex; gap: 14px; flex-wrap: wrap; font-size: 13px; }}
.nav-links a {{ color: var(--dim); }}
.nav-links a:hover {{ color: var(--mint); text-decoration: none; }}
.wrap {{ max-width: 1020px; margin: 0 auto; padding: 26px 20px 68px; }}
.crumb {{ font-size: 13px; color: var(--dim); margin-bottom: 16px; }}
.hero {{
  background: linear-gradient(135deg, rgba(52,211,153,.11), rgba(96,165,250,.08));
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 28px 24px;
  margin-bottom: 22px;
}}
.badge {{
  display: inline-block;
  font-size: 12px;
  font-weight: 600;
  color: var(--mint);
  background: rgba(52,211,153,.14);
  border: 1px solid rgba(52,211,153,.35);
  padding: 3px 11px;
  border-radius: 999px;
  margin-bottom: 12px;
}}
h1 {{ margin: 0 0 10px; font-size: 27px; line-height: 1.32; }}
.sub {{ margin: 0 0 18px; color: var(--dim); font-size: 15px; }}
.hero-actions {{ display: flex; gap: 12px; flex-wrap: wrap; align-items: center; }}
.btn-primary {{
  display: inline-block;
  background: var(--mint);
  color: #062117;
  font-weight: 700;
  padding: 10px 18px;
  border-radius: 10px;
  font-size: 14px;
}}
.btn-primary:hover {{ filter: brightness(1.06); text-decoration: none; }}
.btn-ghost {{
  display: inline-block;
  background: var(--surface);
  color: var(--txt);
  border: 1px solid var(--line);
  padding: 10px 16px;
  border-radius: 10px;
  font-size: 14px;
}}
.btn-ghost:hover {{ border-color: var(--mint); color: var(--mint); text-decoration: none; }}
.verdict {{
  background: var(--surface);
  border: 1px solid var(--line);
  border-left: 4px solid var(--mint);
  border-radius: 12px;
  padding: 16px 20px;
  margin-bottom: 26px;
}}
.verdict-label {{
  font-size: 12px;
  font-weight: 700;
  color: var(--amber);
  letter-spacing: .04em;
  margin-bottom: 6px;
}}
.verdict p {{ margin: 0; font-size: 14.5px; }}
section.block {{
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 22px;
  margin-bottom: 22px;
}}
section.block h2 {{ margin: 0 0 14px; font-size: 20px; line-height: 1.35; }}
.table-wrap {{ overflow-x: auto; }}
table {{
  width: 100%;
  border-collapse: collapse;
  min-width: 620px;
  font-size: 14px;
}}
th, td {{
  padding: 12px 14px;
  border-bottom: 1px solid var(--line);
  text-align: left;
  vertical-align: top;
}}
th {{
  background: var(--surface2);
  color: var(--txt);
  font-weight: 700;
}}
td.dim-col {{ color: var(--blue); font-weight: 600; white-space: nowrap; }}
td.win-col {{ color: var(--mint); background: rgba(52,211,153,.06); font-weight: 600; }}
.steps-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 14px;
}}
.step-card {{
  background: var(--surface2);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 16px;
}}
.step-num {{
  font-size: 11px;
  font-weight: 700;
  color: var(--mint);
  letter-spacing: .08em;
  margin-bottom: 6px;
}}
.step-card h3 {{ margin: 0 0 8px; font-size: 15.5px; }}
.step-card p {{ margin: 0; color: var(--dim); font-size: 13.5px; }}
.tips-list {{ margin: 0; padding-left: 20px; }}
.tips-list li {{ margin-bottom: 10px; color: var(--txt); font-size: 14px; }}
.tips-list li:last-child {{ margin-bottom: 0; }}
.faq-item {{
  background: var(--surface2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 10px;
}}
.faq-item:last-child {{ margin-bottom: 0; }}
.faq-item summary {{
  cursor: pointer;
  font-weight: 700;
  font-size: 15px;
  color: var(--txt);
}}
.faq-item p {{ margin: 10px 0 0; color: var(--dim); font-size: 14px; }}
.rel-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 12px;
}}
.rel-card {{
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: var(--surface2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 14px;
  color: var(--txt);
  transition: border-color .15s ease, transform .15s ease;
}}
.rel-card:hover {{ border-color: var(--mint); transform: translateY(-2px); text-decoration: none; }}
.rel-cat {{ font-size: 11px; color: var(--blue); font-weight: 600; }}
.rel-card strong {{ font-size: 15px; color: var(--mint); }}
.rel-card span:last-child {{ font-size: 13px; color: var(--dim); }}
.cta-box {{
  background: linear-gradient(135deg, rgba(96,165,250,.10), rgba(52,211,153,.10));
  border: 1px solid rgba(52,211,153,.35);
  border-radius: 16px;
  padding: 22px;
}}
.cta-box h2 {{ margin: 0 0 8px; font-size: 19px; }}
.cta-box > p {{ margin: 0 0 16px; color: var(--dim); font-size: 14px; }}
.cta-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 12px;
}}
.cta-item {{
  background: rgba(19,27,44,.9);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 14px;
}}
.cta-item h3 {{ margin: 0 0 6px; font-size: 15px; }}
.cta-item p {{ margin: 0 0 10px; font-size: 13px; color: var(--dim); }}
footer {{ margin-top: 28px; text-align: center; font-size: 13px; color: var(--dim); }}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="./">← 返回首页 · <span>2026 免费无广告神器清单</span></a>
    <nav class="nav-links" aria-label="页内导航">
      <a href="#compare">核心对比表</a>
      <a href="#steps">实操步骤</a>
      <a href="#tips">避坑要点</a>
      <a href="#faq">常见问题</a>
      <a href="{OFFLINE_TOOLS_URL}" target="_blank" rel="noopener">免费离线试用台 ↗</a>
    </nav>
  </div>
</header>

<div class="wrap">
  <div class="crumb"><a href="./">首页</a> / {esc(page["category"])} / {esc(page["card_title"])}</div>

  <section class="hero">
    <span class="badge">{esc(page["badge"])}</span>
    <h1>{esc(page["h1"])}</h1>
    <p class="sub">{esc(page["subtitle"])}</p>
    <div class="hero-actions">
      <a class="btn-primary" href="{esc(page["free_url"])}" target="_blank" rel="noopener">前往 {esc(page["free_name"])} 官网 &rarr;</a>
      <a class="btn-ghost" href="./">查看全部 12 款免费神器清单</a>
    </div>
  </section>

  <div class="verdict">
    <div class="verdict-label">⚡ 一句话结论 | TL;DR VERDICT</div>
    <p>{esc(page["verdict"])}</p>
  </div>

  <section id="compare" class="block">
    <h2>📊 {esc(page["free_name"])} vs {esc(page["paid_name"])} 深度对比</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>{th_html}</tr></thead>
        <tbody>{''.join(tr_html)}</tbody>
      </table>
    </div>
  </section>

  <section id="steps" class="block">
    <h2>🛠️ 4 步快速上手实操指南</h2>
    <div class="steps-grid">
      {''.join(steps_html)}
    </div>
  </section>

  <section id="tips" class="block">
    <h2>💡 实测进阶技巧与避坑要点</h2>
    <ul class="tips-list">
      {tips_html}
    </ul>
  </section>

  <section id="faq" class="block">
    <h2>❓ 常见问题解答（FAQ）</h2>
    {''.join(faqs_html)}
  </section>

  <section class="block">
    <h2>🔗 更多高性价比免费平替对比</h2>
    <div class="rel-grid">
      {''.join(related_html)}
    </div>
  </section>

  <section class="cta-box">
    <h2>🚀 获取更多 0 广告免费神器与纯本地离线工具</h2>
    <p>持续实测真正省钱、无弹窗、不上传隐私的开源与本地效率方案，欢迎收藏并关注更新：</p>
    <div class="cta-grid">
      <div class="cta-item">
        <h3>📺 YouTube 实测短视频频道</h3>
        <p>60 秒直观演示免费神器安装避坑、参数设置与提效技巧。</p>
        <a href="{YOUTUBE_URL}" target="_blank" rel="noopener">订阅 YouTube 频道 &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>𝕏 X (Twitter) 每日效率速递</h3>
        <p>第一时间同步新发现的开源平替、离线工具发布与实战笔记。</p>
        <a href="{X_URL}" target="_blank" rel="noopener">关注 @GDYJYNK &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>🧰 Offline Pro Tools 免费离线试用台</h3>
        <p>100% 浏览器本地运行的离线专业工具集（CSV 清洗、闪卡转换、安全扫描），数据绝不离机。</p>
        <a href="{OFFLINE_TOOLS_URL}" target="_blank" rel="noopener">立即免费打开试用 &rarr;</a>
      </div>
    </div>
  </section>

  <footer>
    <a href="./">返回首页</a> · 开源托管于 <a href="https://github.com/Aa8601213213/free-no-ads-tools-2026" target="_blank" rel="noopener">GitHub (Aa8601213213/free-no-ads-tools-2026)</a> · Updated {LASTMOD}
  </footer>
</div>
</body>
</html>
"""


def render_index() -> str:
    guide_cards = []
    for p in PAGES:
        guide_cards.append(
            f'      <a class="guide-card" href="./{p["slug"]}.html">\n'
            f'        <div class="guide-top"><span class="pill">{esc(p["category"])}</span><span class="guide-arrow">深度对比 &rarr;</span></div>\n'
            f'        <h3>{esc(p["card_title"])}</h3>\n'
            f'        <p>{esc(p["card_sub"])}</p>\n'
            f'      </a>'
        )
    guides_html = "\n".join(guide_cards)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>2026 告别收费与广告：12 个永久免费纯净神器清单与深度平替对比 | Best Free Open-Source Alternatives</title>
<meta name="description" content="2026 精选 12 款永久免费、无广告、开源纯净效率神器及 12 篇付费软件免费平替深度对比指南：LocalSend、Wormhole、PDF24、Everything、Geek Uninstaller、WizTree、RustDesk、OBS、HandBrake、LibreOffice、Bitwarden、7-Zip。">
<meta name="keywords" content="免费软件,开源软件,无广告工具,Windows神器,Adobe Acrobat免费替代,WeTransfer替代,AirDrop Windows,TeamViewer替代,Office免费替代,LocalSend,PDF24,Everything,WizTree,OBS,HandBrake,Bitwarden,7-Zip,free tools,open source alternatives,no ads">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{BASE_URL}/">
<meta property="og:type" content="website">
<meta property="og:title" content="2026 告别收费与广告：12 个永久免费纯净神器清单与深度平替对比 | Best Free Open-Source Alternatives">
<meta property="og:description" content="12 款真正免费、零广告、开箱即用的跨平台与 Windows 效率神器清单 + 12 篇付费软件平替对比教程，彻底告别会员订阅与弹窗捆绑。">
<meta property="og:url" content="{BASE_URL}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="12 Best Free No-Ads Open-Source Tools &amp; Comparison Guides (2026)">
<meta name="twitter:description" content="Curated bilingual list of 12 ad-free utilities &amp; 12 deep comparison guides: PDF24, Wormhole, LocalSend, WizTree, Geek, OBS, Bitwarden, 7-Zip, RustDesk, LibreOffice, Everything, HandBrake.">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "name": "2026 告别收费与广告：12 个永久免费纯净神器清单 | Best Free Open-Source Alternatives",
  "url": "{BASE_URL}/",
  "numberOfItems": 12,
  "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "PDF24 Tools (Free Adobe Acrobat Alternative)", "url": "{BASE_URL}/free-adobe-acrobat-alternative.html"}},
    {{"@type": "ListItem", "position": 2, "name": "Wormhole (Free WeTransfer 10GB Alternative)", "url": "{BASE_URL}/free-wetransfer-10gb-alternative.html"}},
    {{"@type": "ListItem", "position": 3, "name": "LocalSend & PairDrop (Free AirDrop for Windows & Android)", "url": "{BASE_URL}/free-airdrop-windows-android.html"}},
    {{"@type": "ListItem", "position": 4, "name": "WizTree (Free TreeSize Disk Analyzer)", "url": "{BASE_URL}/free-treesize-disk-analyzer.html"}},
    {{"@type": "ListItem", "position": 5, "name": "Geek Uninstaller (Free Revo Uninstaller Alternative)", "url": "{BASE_URL}/free-revo-uninstaller-alternative.html"}},
    {{"@type": "ListItem", "position": 6, "name": "OBS Studio (Free Loom & Bandicam Alternative)", "url": "{BASE_URL}/free-loom-screen-recorder-alternative.html"}},
    {{"@type": "ListItem", "position": 7, "name": "Bitwarden (Free 1Password Alternative)", "url": "{BASE_URL}/free-1password-alternative.html"}},
    {{"@type": "ListItem", "position": 8, "name": "7-Zip (Free WinRAR No-Ads Alternative)", "url": "{BASE_URL}/free-winrar-no-ads-alternative.html"}},
    {{"@type": "ListItem", "position": 9, "name": "RustDesk (Free TeamViewer Alternative)", "url": "{BASE_URL}/free-teamviewer-alternative-rustdesk.html"}},
    {{"@type": "ListItem", "position": 10, "name": "LibreOffice & ONLYOFFICE (Free Microsoft Office Alternative)", "url": "{BASE_URL}/free-microsoft-office-alternative.html"}},
    {{"@type": "ListItem", "position": 11, "name": "Everything (Free Windows Search Alternative)", "url": "{BASE_URL}/free-windows-search-alternative.html"}},
    {{"@type": "ListItem", "position": 12, "name": "HandBrake (Free Video Compressor)", "url": "{BASE_URL}/free-video-compressor-handbrake.html"}}
  ]
}}
</script>
<style>
:root {{
  --bg: #0b101b;
  --surface: #131b2c;
  --surface2: #19243a;
  --line: #253452;
  --txt: #e9effa;
  --dim: #95a7c4;
  --mint: #34d399;
  --blue: #60a5fa;
  --amber: #fbbf24;
  --radius: 12px;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--txt);
  font: 15px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Roboto, sans-serif;
}}
a {{ color: var(--mint); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.wrap {{ max-width: 1080px; margin: 0 auto; padding: 28px 20px 72px; }}
.hero {{
  background: linear-gradient(135deg, rgba(52,211,153,.10), rgba(96,165,250,.08));
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 28px 24px;
  margin-bottom: 24px;
}}
.badge {{
  display: inline-block;
  font-size: 12px;
  font-weight: 600;
  color: var(--mint);
  background: rgba(52,211,153,.14);
  border: 1px solid rgba(52,211,153,.35);
  padding: 3px 10px;
  border-radius: 999px;
  margin-bottom: 12px;
}}
h1 {{ margin: 0 0 10px; font-size: 26px; line-height: 1.3; }}
.sub {{ margin: 0; color: var(--dim); font-size: 14px; }}
.controls {{
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  align-items: center;
  margin-bottom: 18px;
}}
.search {{
  flex: 1 1 240px;
  background: var(--surface);
  border: 1px solid var(--line);
  color: var(--txt);
  padding: 10px 14px;
  border-radius: 10px;
  font-size: 14px;
}}
.tab {{
  background: var(--surface);
  border: 1px solid var(--line);
  color: var(--dim);
  padding: 8px 13px;
  border-radius: 999px;
  cursor: pointer;
  font-size: 13px;
}}
.tab.active, .tab:hover {{
  background: rgba(52,211,153,.16);
  color: var(--mint);
  border-color: rgba(52,211,153,.45);
}}
.grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
  gap: 14px;
}}
.card {{
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: transform .15s ease, border-color .15s ease;
}}
.card:hover {{ transform: translateY(-2px); border-color: var(--mint); }}
.card-top {{ display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 6px; }}
.card h2 {{ margin: 0; font-size: 18px; }}
.pill {{
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--surface2);
  color: var(--blue);
  border: 1px solid var(--line);
  white-space: nowrap;
}}
.desc {{ color: var(--txt); font-size: 14px; margin: 6px 0; }}
.en {{ color: var(--dim); font-size: 13px; margin: 0 0 10px; }}
.meta {{ font-size: 12px; color: var(--dim); margin-bottom: 12px; }}
.meta b {{ color: var(--amber); font-weight: 600; }}
.card-actions {{ display: flex; gap: 8px; }}
.btn {{
  flex: 1;
  display: inline-block;
  text-align: center;
  background: rgba(52,211,153,.14);
  color: var(--mint);
  border: 1px solid rgba(52,211,153,.4);
  padding: 8px 10px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
}}
.btn:hover {{ background: rgba(52,211,153,.24); text-decoration: none; }}
.btn-sub {{
  flex: 1;
  display: inline-block;
  text-align: center;
  background: var(--surface2);
  color: var(--txt);
  border: 1px solid var(--line);
  padding: 8px 10px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
}}
.btn-sub:hover {{ border-color: var(--blue); color: var(--blue); text-decoration: none; }}
.guides {{
  margin-top: 34px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 24px 22px;
}}
.guides h2 {{ margin: 0 0 6px; font-size: 20px; }}
.guides-sub {{ margin: 0 0 16px; color: var(--dim); font-size: 13.5px; }}
.guides-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 12px;
}}
.guide-card {{
  display: block;
  background: var(--surface2);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 15px;
  color: var(--txt);
  transition: transform .15s ease, border-color .15s ease;
}}
.guide-card:hover {{ transform: translateY(-2px); border-color: var(--mint); text-decoration: none; }}
.guide-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }}
.guide-arrow {{ font-size: 12px; color: var(--mint); font-weight: 600; }}
.guide-card h3 {{ margin: 0 0 6px; font-size: 15.5px; color: var(--txt); }}
.guide-card p {{ margin: 0; font-size: 13px; color: var(--dim); line-height: 1.55; }}
.resources {{
  margin-top: 28px;
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 22px;
}}
.resources h2 {{ margin: 0 0 12px; font-size: 18px; }}
.res-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; }}
.res-item {{
  background: var(--surface2);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 14px;
}}
.res-item h3 {{ margin: 0 0 6px; font-size: 15px; }}
.res-item p {{ margin: 0 0 8px; font-size: 13px; color: var(--dim); }}
footer {{ margin-top: 28px; text-align: center; font-size: 13px; color: var(--dim); }}
</style>
</head>
<body>
<div class="wrap">
  <section class="hero">
    <span class="badge">2026 纯净精选 · 0 广告 · 永久免费 / 开源 · 含 12 篇深度平替对比</span>
    <h1>2026 告别收费与广告：12 个永久免费纯净神器清单</h1>
    <p class="sub">Best Free Open-Source &amp; Ad-Free Alternatives — 文件传输、PDF 办公、Windows 加速清理、远程控制、音视频与隐私安全官方直达导航与深度对比指南。</p>
  </section>

  <div class="controls">
    <input id="q" class="search" type="search" placeholder="搜索工具名、场景或平替软件（如 PDF / 录屏 / 传文件 / 密码 / 远控）...">
    <button class="tab active" data-cat="all">全部 (12)</button>
    <button class="tab" data-cat="transfer">文件与 PDF</button>
    <button class="tab" data-cat="windows">Windows 提速</button>
    <button class="tab" data-cat="media">影音与录屏</button>
    <button class="tab" data-cat="privacy">隐私与办公</button>
  </div>

  <main id="grid" class="grid"></main>

  <section id="guides" class="guides">
    <h2>📚 12 篇「付费软件免费平替」深度对比与实操指南</h2>
    <p class="guides-sub">每篇均附完整功能/价格/隐私对比表、4 步上手配置与避坑 FAQ，直击最高频办公与装机痛点：</p>
    <div class="guides-grid">
{guides_html}
    </div>
  </section>

  <section class="resources">
    <h2>🧰 延伸免费工具与实测频道 | More Free Tools &amp; Channels</h2>
    <div class="res-grid">
      <div class="res-item">
        <h3>Offline Pro Tools 离线试用台</h3>
        <p>100% 浏览器本地离线工具：Shopify 29 列 CSV 清洗、NotebookLM 转 Anki 闪卡、AgentShield 配置安全扫描。</p>
        <a href="{OFFLINE_TOOLS_URL}" target="_blank" rel="noopener">立即打开 &rarr;</a>
      </div>
      <div class="res-item">
        <h3>YouTube 实测短视频</h3>
        <p>同款免费神器 60 秒上手演示、参数配置与避坑实测。</p>
        <a href="{YOUTUBE_URL}" target="_blank" rel="noopener">访问频道 &rarr;</a> · <a href="https://youtube.com/shorts/PvXr7To1OXY" target="_blank" rel="noopener">首期视频</a>
      </div>
      <div class="res-item">
        <h3>X (Twitter) 效率速递</h3>
        <p>实时分享最新开源平替软件、本地离线工具与实测避坑。</p>
        <a href="{X_URL}" target="_blank" rel="noopener">关注 @GDYJYNK &rarr;</a>
      </div>
      <div class="res-item">
        <h3>itch.io 独立离线工具商店</h3>
        <p>更多一次性买断、纯本地运行的专业桌面与离线工具。</p>
        <a href="https://yjynkiaw.itch.io/" target="_blank" rel="noopener">前往商店 &rarr;</a>
      </div>
    </div>
  </section>

  <footer>
    开源托管于 <a href="https://github.com/Aa8601213213/free-no-ads-tools-2026" target="_blank" rel="noopener">GitHub (Aa8601213213/free-no-ads-tools-2026)</a> · MIT License · <a href="./sitemap.xml">Sitemap</a> · Updated {LASTMOD}
  </footer>
</div>

<script>
const TOOLS = [
  {{name:'LocalSend', cat:'transfer', tag:'开源 · 文件传输', zh:'局域网跨平台免登录满速互传文件与原图，无需公网流量。', en:'Open-source cross-platform LAN file sharing alternative to AirDrop.', replaces:'Apple AirDrop / 微信传图', plat:'Win / macOS / Linux / iOS / Android', url:'https://localsend.org/', guide:'./free-airdrop-windows-android.html'}},
  {{name:'Wormhole', cat:'transfer', tag:'免费 · 加密分享', zh:'端到端加密网页临时大文件分享，免注册最高支持 10GB，24 小时自动销毁。', en:'End-to-end encrypted temporary file sharing up to 10GB in browser.', replaces:'WeTransfer / 限速网盘', plat:'Web 全平台', url:'https://wormhole.app/', guide:'./free-wetransfer-10gb-alternative.html'}},
  {{name:'PDF24 Tools', cat:'transfer', tag:'免费 · PDF 全能', zh:'100% 免费无水印 PDF 合并、拆分、压缩、OCR、转格式，提供离线桌面版。', en:'Completely free, watermark-free PDF toolbox with offline Windows desktop app.', replaces:'Adobe Acrobat / WPS 会员', plat:'Web / Windows', url:'https://tools.pdf24.org/', guide:'./free-adobe-acrobat-alternative.html'}},
  {{name:'Everything', cat:'windows', tag:'免费 · 毫秒搜索', zh:'Windows NTFS 毫秒级本地文件瞬间检索，内存占用极低。', en:'Instant filename search engine for Windows NTFS volumes.', replaces:'Windows 慢速搜索', plat:'Windows', url:'https://www.voidtools.com/', guide:'./free-windows-search-alternative.html'}},
  {{name:'Geek Uninstaller', cat:'windows', tag:'绿色 · 深度卸载', zh:'单文件绿色版，卸载软件后自动深度扫描并清理注册表与文件夹残留。', en:'Portable lightweight uninstaller with deep leftover & registry cleanup.', replaces:'Revo Pro / 流氓管家', plat:'Windows', url:'https://geekuninstaller.com/', guide:'./free-revo-uninstaller-alternative.html'}},
  {{name:'WizTree', cat:'windows', tag:'免费 · 磁盘分析', zh:'直接读取 MFT 秒级扫描全盘空间，树状色块一眼定位占用大文件。', en:'Ultra-fast MFT disk space analyzer with visual treemap.', replaces:'TreeSize Pro / WinDirStat', plat:'Windows', url:'https://diskanalyzer.com/', guide:'./free-treesize-disk-analyzer.html'}},
  {{name:'OBS Studio', cat:'media', tag:'开源 · 录屏推流', zh:'专业级开源录屏与直播工具，支持多场景与硬件加速，无水印无时长限制。', en:'Industry-standard open-source screen recorder & live streaming studio.', replaces:'Loom Pro / Bandicam', plat:'Win / macOS / Linux', url:'https://obsproject.com/', guide:'./free-loom-screen-recorder-alternative.html'}},
  {{name:'HandBrake', cat:'media', tag:'开源 · 视频转码', zh:'开源高压缩比视频转码神器，批量压缩 MP4/MKV/WebM，画质精准可控。', en:'Open-source video transcoder for high-efficiency batch compression.', replaces:'付费格式转换器', plat:'Win / macOS / Linux', url:'https://handbrake.fr/', guide:'./free-video-compressor-handbrake.html'}},
  {{name:'RustDesk', cat:'privacy', tag:'开源 · 远程控制', zh:'Rust 开源高清远程桌面，不误判商用断连，支持自建私有高速中继。', en:'Open-source remote desktop with self-hosting & no commercial nag.', replaces:'TeamViewer / 向日葵限速', plat:'Win / macOS / Linux / Mobile', url:'https://rustdesk.com/', guide:'./free-teamviewer-alternative-rustdesk.html'}},
  {{name:'LibreOffice & ONLYOFFICE', cat:'privacy', tag:'开源 · 离线办公', zh:'零广告离线读写 Word/Excel/PPT，告别订阅续费与弹窗捆绑。', en:'Ad-free open-source desktop office suites for DOCX, XLSX, PPTX.', replaces:'Microsoft 365 / WPS 会员', plat:'Win / macOS / Linux', url:'https://www.libreoffice.org/', guide:'./free-microsoft-office-alternative.html'}},
  {{name:'Bitwarden', cat:'privacy', tag:'开源 · 密码管理', zh:'开源零知识端到端加密密码管理器，免费版全平台无限设备同步。', en:'Open-source zero-knowledge password manager with unlimited free sync.', replaces:'1Password / LastPass', plat:'全平台 + 浏览器插件', url:'https://bitwarden.com/', guide:'./free-1password-alternative.html'}},
  {{name:'7-Zip', cat:'privacy', tag:'开源 · 极速解压', zh:'开源零广告高压缩率解压缩神器，彻底告别弹窗与捆绑安装。', en:'Fast, ad-free open-source file archiver with high compression ratio.', replaces:'WinRAR 弹窗 / 好压', plat:'Windows / Linux / macOS', url:'https://www.7-zip.org/', guide:'./free-winrar-no-ads-alternative.html'}}
];

let curCat = 'all';
const grid = document.getElementById('grid');
const qInput = document.getElementById('q');

function render() {{
  const kw = qInput.value.trim().toLowerCase();
  const list = TOOLS.filter(t => {{
    if (curCat !== 'all' && t.cat !== curCat) return false;
    if (!kw) return true;
    return (t.name + ' ' + t.tag + ' ' + t.zh + ' ' + t.en + ' ' + t.replaces + ' ' + t.plat).toLowerCase().includes(kw);
  }});
  grid.innerHTML = list.map(t => `
    <article class="card">
      <div>
        <div class="card-top">
          <h2>${{t.name}}</h2>
          <span class="pill">${{t.tag}}</span>
        </div>
        <p class="desc">${{t.zh}}</p>
        <p class="en">${{t.en}}</p>
        <div class="meta">平替：<b>${{t.replaces}}</b> &middot; 平台：${{t.plat}}</div>
      </div>
      <div class="card-actions">
        <a class="btn" href="${{t.url}}" target="_blank" rel="noopener">官网 &rarr;</a>
        <a class="btn-sub" href="${{t.guide}}">深度对比 &rarr;</a>
      </div>
    </article>
  `).join('');
}}

document.querySelectorAll('.tab').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    curCat = btn.dataset.cat;
    render();
  }});
}});
qInput.addEventListener('input', render);
render();
</script>
</body>
</html>
"""


def render_sitemap() -> str:
    urls = [
        f"""  <url>
    <loc>{BASE_URL}/</loc>
    <lastmod>{LASTMOD}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>"""
    ]
    for p in PAGES:
        urls.append(
            f"""  <url>
    <loc>{BASE_URL}/{p['slug']}.html</loc>
    <lastmod>{LASTMOD}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>"""
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def render_robots() -> str:
    return (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    generated = []
    for p in PAGES:
        out_path = root / f"{p['slug']}.html"
        out_path.write_text(render_page(p), encoding="utf-8", newline="\n")
        generated.append((out_path.name, out_path.stat().st_size))

    (root / "index.html").write_text(render_index(), encoding="utf-8", newline="\n")
    (root / "sitemap.xml").write_text(render_sitemap(), encoding="utf-8", newline="\n")
    (root / "robots.txt").write_text(render_robots(), encoding="utf-8", newline="\n")

    print(f"Generated {len(generated)} SEO landing pages + index.html + sitemap.xml + robots.txt:")
    for name, size in generated:
        print(f"  - {name} ({size:,} bytes)")
    print(f"  - index.html ({(root / 'index.html').stat().st_size:,} bytes)")
    print(f"  - sitemap.xml ({(root / 'sitemap.xml').stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
