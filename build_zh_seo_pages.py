# -*- coding: utf-8 -*-
"""
Chinese Programmatic SEO Matrix Generator (12 High-Intent CN Pages + zh/index.html)
+ Bilingual Switcher for root index.html + 26-URL sitemap.xml + IndexNow Key File.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from typing import Any

BASE_URL = "https://aa8601213213.github.io/free-no-ads-tools-2026"
LASTMOD = "2026-12-13"
INDEXNOW_KEY = "b7e4c9a2f1d84e6b9c3a5d7f2e8a4b1c"

BILIBILI_URL = "https://space.bilibili.com/105344475"
ZHIHU_URL = "https://zhuanlan.zhihu.com/p/2112173795482022105"
YOUTUBE_URL = "https://www.youtube.com/channel/UC8QCqAvwz2f_v2i-WXO131w"
OFFLINE_TOOLS_URL = "https://aa8601213213.github.io/offline-pro-tools/"

EN_SLUGS = [
    "free-adobe-acrobat-alternative",
    "free-wetransfer-10gb-alternative",
    "free-airdrop-windows-android",
    "free-treesize-disk-analyzer",
    "free-revo-uninstaller-alternative",
    "free-loom-screen-recorder-alternative",
    "free-1password-alternative",
    "free-winrar-no-ads-alternative",
    "free-teamviewer-alternative-rustdesk",
    "free-microsoft-office-alternative",
    "free-windows-search-alternative",
    "free-video-compressor-handbrake",
]

ZH_PAGES: list[dict[str, Any]] = [
    {
        "slug": "pdf-qushuiyin-hebing",
        "en_slug": "free-adobe-acrobat-alternative",
        "cat_key": "office",
        "category": "PDF 办公",
        "tool_name": "PDF24 Tools / Creator",
        "tool_url": "https://tools.pdf24.org/",
        "paid_name": "WPS 超级会员 / Adobe Acrobat",
        "badge": "免费PDF去水印合并 · 无页数限制 · 支持纯离线桌面版",
        "title": "2026 免费PDF去水印合并神器推荐：PDF24 实测对比 WPS 会员与 Adobe Acrobat",
        "h1": "免费PDF去水印合并与转换：PDF24 永久免费无广告实测攻略",
        "subtitle": "合并拆分、无损压缩、去页眉水印、OCR 识别与 PDF 转 Word 全部免费，提供 100% 本机离线 Windows 客户端，不强制传云端。",
        "meta_desc": "还在为 WPS 导出 PDF 要开会员、在线网站限制 3 页还带水印发愁？实测永久免费无广告的 PDF24 工具箱与离线版，附详细对比表、4步防踩坑操作与常见问答。",
        "keywords": "免费PDF去水印合并,PDF合并免费无水印,PDF压缩工具免费,PDF24下载教程,WPS PDF免费平替,离线PDF编辑器",
        "card_title": "免费PDF去水印合并神器",
        "card_sub": "PDF24 Tools：无水印合并压缩、OCR 文字识别与离线桌面端完整对比",
        "verdict": "日常办公 90% 的 PDF 需求（合并拆分、压小体积、删页面/去水印层、OCR 识别扫描件、转 Word/图片），直接用 PDF24 Creator 本地桌面版即可全部免费搞定，个人和公司商用均零费用、零水印。",
        "compare_headers": ["对比项目", "PDF24 Creator（推荐）", "WPS PDF 会员", "Adobe Acrobat Pro"],
        "compare_rows": [
            ["收费情况", "个人与企业商用均永久免费", "超级会员约 ¥148–¥248/年", "订阅制约 ¥140+/月"],
            ["水印与页数限制", "0 广告、0 水印、不限页数与大小", "免费版仅支持前几页或强制加水印", "无水印但需付费激活"],
            ["隐私与离线处理", "桌面版 100% 本地断网运算，不上传", "部分格式转换需上传云端服务器", "支持本地但默认开云同步"],
            ["核心功能覆盖", "合并/拆分/压缩/去水印/OCR/转Word/加密", "常规合并转换与云文档协作", "全功能 + 专业印刷预检"],
            ["软件体积与干净度", "约 200MB，无后台弹窗广告", "300MB+，常驻托盘与会员推广弹窗", "1.5GB+，多项后台驻留服务"],
        ],
        "steps": [
            ("认准官方正版入口，避开国内下载站捆绑", "直接访问官网 tools.pdf24.org，临时小文件可网页直接处理；涉及合同、财务报表或证件扫描件，务必点击下载 Windows 离线版 PDF24 Creator。"),
            ("安装时按需精简组件，全程零流氓插件", "双击安装包一路默认下一步即可，官方安装器不含任何浏览器主页劫持或捆绑软件；如果不需要系统虚拟打印机，可在界面中按需关闭。"),
            ("拖拽批量合并与去水印/删多余页", "打开桌面端「PDF24 工具箱」，点击「合并 PDF」拖入多份文档即可自由拖动排序；若需清除叠加水印或多余广告页，可使用「编辑 PDF」直接选中水印图层删除或裁剪页面边缘。"),
            ("自定义 DPI 无损压缩与本地中文 OCR", "遇到几十兆的扫描合同无法上传系统，选「压缩 PDF」，将 DPI 设为 144、图片质量 75%，体积常可缩小 70% 且打印清晰；用「OCR」时首次勾选简体中文包即可离线提取文字。"),
        ],
        "tips": [
            "百度搜索「PDF去水印」排在前排的多数是付费套壳站，点进去传完文件才弹微信扫码收费，建议直接收藏 tools.pdf24.org。",
            "如果水印已和扫描底图合并为纯图片，可用 PDF24 先转高清图片或配合本地 OCR 重建纯文字双层 PDF，避免破坏正文排版。",
            "macOS 或 Linux 用户可使用 PDF24 网页版（德国服务器处理，1 小时自动删除），或本地部署开源的 Stirling-PDF。",
        ],
        "faqs": [
            ("PDF24 合并和去水印真的完全免费吗？", "是的，PDF24 网页版与 Windows 离线桌面版均永久免费，不限制导出次数和页数，也不会在成品里偷偷加品牌水印。"),
            ("处理公司机密合同用 PDF24 安全吗？", "非常安全，但前提是下载安装 PDF24 Creator 离线桌面版。离线版所有运算均在本地电脑完成，拔掉网线也能正常合并、压缩与加密。"),
            ("为什么我在其他网站下的 PDF24 有广告？", "因为下载到了国内第三方高速下载器捆绑包。请务必只从 tools.pdf24.org 官网获取安装包，正版软件界面干净无任何弹窗。"),
            ("PDF24 转 Word 排版会乱吗？", "对于文字版 PDF，PDF24 转换准确率很高；如果是拍照或倾斜扫描件，建议先在工具箱里跑一遍中文 OCR 识别后再转 Word。"),
        ],
        "related": ["mianfei-bangong-ruanjian-libreoffice", "yuancheng-fa-10g-dawenjian", "mianfei-wuguanggao-jieya"],
    },
    {
        "slug": "c-pan-qingli-shenqi",
        "en_slug": "free-treesize-disk-analyzer",
        "cat_key": "windows",
        "category": "系统提速",
        "tool_name": "WizTree + Geek Uninstaller",
        "tool_url": "https://diskanalyzer.com/",
        "paid_name": "某安全管家 / TreeSize 收费版",
        "badge": "C盘清理神器 · 3秒扫完1TB · 零流氓驻留",
        "title": "2026 C盘清理神器推荐：WizTree + Geek 深度释放几十G空间（告别流氓管家）",
        "h1": "C盘爆红怎么办？2026 最强免费 C盘清理神器 WizTree + Geek 实测指南",
        "subtitle": "告别越清越卡的流氓安全卫士！WizTree 直接读取磁盘索引 3 秒扫出几十 G 隐形垃圾，搭配 Geek 彻底卸载残留软件。",
        "meta_desc": "Windows C盘爆红空间不足，用电脑管家越清越卡还弹广告？实测免费绿色的 C盘清理组合 WizTree 与 Geek Uninstaller，3秒定位大文件，附防误删避坑指南。",
        "keywords": "C盘清理神器,C盘爆红怎么清理,Windows磁盘空间分析,WizTree教程,Geek Uninstaller,免费无广告C盘清理",
        "card_title": "C盘清理神器（3秒揪大文件）",
        "card_sub": "WizTree + Geek：秒扫 MFT 揪出微信缓存与隐形大文件，彻底卸载残留",
        "verdict": "C 盘爆红的真正元凶 90% 是微信/QQ 聊天记录、视频缓存、休眠文件与旧软件残留。用 WizTree 3 秒揪出前 10 大占坑文件夹，再用 Geek 深度卸载无用程序，比任何付费清理大师都快 10 倍且零广告。",
        "compare_headers": ["对比项目", "WizTree + Geek（推荐）", "某安全卫士/电脑管家", "TreeSize Pro 收费版"],
        "compare_rows": [
            ["扫描 1TB 硬盘耗时", "约 2–4 秒（直读 NTFS MFT）", "2–5 分钟（容易卡死假死）", "10–30 秒"],
            ["费用与广告", "个人永久免费、0 广告、有绿色便携版", "免费但全家桶弹窗、强推会员清理", "约 $60+ 付费买断"],
            ["后台资源占用", "用完即关，0 后台进程、0 驻留", "开机常驻多进程，拖慢老电脑", "按需启动"],
            ["软件卸载残留清理", "Geek 自动深扫注册表与隐藏文件夹", "常漏删且诱导装自家软件商店", "无卸载功能"],
            ["可视化定位精度", "树状色块一眼看穿最大单个文件", "笼统归类，不敢乱点怕误删", "支持树状图"],
        ],
        "steps": [
            ("下载免安装绿色便携版，用完直接关闭", "前往 diskanalyzer.com 下载 WizTree Portable（绿色解压即用）以及 geekuninstaller.com 下载 3MB 单文件 Geek Uninstaller，完全不往系统写多余服务。"),
            ("管理员权限启动 WizTree，3 秒透视 C 盘", "右键以管理员身份运行 WizTree，选中 C 盘点击「扫描」，3 秒后切换底部「文件」视图按体积降序，或直接看彩色方块面积最大的区域。"),
            ("精准迁移微信/QQ 缓存与安全清理大户", "优先处理 Users\\你的用户名\\Documents\\WeChat Files（在微信设置里改存 D 盘）、AppData\\Local\\Temp 临时文件以及浏览器旧安装包，切勿手删 Windows 和 Program Files 核心目录。"),
            ("用 Geek 彻底卸载废旧软件与顽固残渣", "打开 Geek Uninstaller 右键卸载长期不用的大软件，卸载完它会自动弹窗扫描该软件在 C 盘 AppData 和注册表的残留文件夹，一键勾选全清。"),
        ],
        "tips": [
            "看到根目录十几 G 的 hiberfil.sys（休眠文件）不要直接删，若台式机不用休眠，可用管理员命令行执行 powercfg -h off 安全释放。",
            "pagefile.sys 是系统虚拟内存，严禁强行删除，否则会导致大型软件或游戏直接闪退。",
            "善用 Windows 自带的「设置 -> 系统 -> 存储 -> 临时文件」清理 Windows 更新旧备份，往往一次就能安全腾出 5–15GB。",
        ],
        "faqs": [
            ("WizTree 为什么比普通清理软件快几十倍？", "因为 WizTree 直接读取 Windows NTFS 分区的主文件表（MFT），无需像传统工具那样逐个文件夹递归遍历，所以 1TB 硬盘只需两三秒。"),
            ("新手用 WizTree 会不会把系统删崩溃？", "只要牢记「不删 C:\\Windows、不删驱动文件夹、不删不明后缀的系统根目录文件」，只清理自己的下载目录、软件缓存、视频素材和 Temp 临时文件夹就非常安全。"),
            ("WizTree 清理完以后需要一直开着吗？", "完全不需要。它只是纯粹的磁盘分析工具，定位清理完直接关闭即可，不占一丝后台内存。"),
            ("Geek Uninstaller 免费版够用吗？", "个人清理 C 盘完全够用。单文件仅 3MB，支持强制删除损坏的顽固程序和深度扫描卸载残留，足够替代付费的 Revo Uninstaller。"),
        ],
        "related": ["diannao-miaosou-wenjian-everything", "mianfei-wuguanggao-jieya", "juyuwang-chuan-dawenjian"],
    },
    {
        "slug": "juyuwang-chuan-dawenjian",
        "en_slug": "free-airdrop-windows-android",
        "cat_key": "transfer",
        "category": "局域网互传",
        "tool_name": "LocalSend & PairDrop",
        "tool_url": "https://localsend.org/",
        "paid_name": "微信文件助手 / Apple AirDrop",
        "badge": "局域网不限速传大文件 · 全平台开源 · 原图原画不压缩",
        "title": "2026 局域网不限速传大文件神器：LocalSend 跨 Windows/安卓/iPhone 满速互传",
        "h1": "告别微信传图压画质与 200MB 限制：局域网不限速传大文件神器 LocalSend",
        "subtitle": "开源免费的跨平台隔空投送！Windows、macOS、iPhone、安卓连同一 Wi-Fi 即可 50–100MB/s 满速传原图和几十 G 视频，断外网也能传。",
        "meta_desc": "电脑和手机之间怎么不限速传几个G大视频和原图？实测全平台开源神器 LocalSend 与免安装网页版 PairDrop，不走外网流量、零压缩、零广告，附防火墙防坑教程。",
        "keywords": "局域网不限速传大文件,手机传电脑大文件免费,Windows替代AirDrop,LocalSend下载使用教程,安卓和iPhone互传原图",
        "card_title": "局域网不限速传大文件",
        "card_sub": "LocalSend + PairDrop：手机电脑跨系统满速传原图视频，彻底告别微信压画质",
        "verdict": "只要手机和电脑连着同一个路由器 Wi-Fi（或手机开热点给电脑），LocalSend 就能绕过公网和网盘，直接跑满千兆局域网带宽，传 5GB 4K 视频不到一分钟，画质零压缩。",
        "compare_headers": ["对比项目", "LocalSend（推荐）", "微信文件传输助手", "Apple AirDrop"],
        "compare_rows": [
            ["单文件体积上限", "无上限（几十 GB 文件夹随便传）", "单文件限 200MB–1GB", "无硬限制但大文件偶发断连"],
            ["跨系统兼容性", "Win / Mac / Linux / iOS / Android 通吃", "全平台但必须登录同一账号", "仅限苹果生态内部"],
            ["传输速度", "局域网满速（实测 30–100MB/s）", "受公网服务器带宽限制", "局域网高速"],
            ["画质与隐私", "100% 原文件局域网加密直传，不过云端", "默认压缩图片视频，文件过腾讯服务器", "原画直传"],
            ["费用与广告", "完全开源免费、0 广告、免注册登录", "免费但极易占满手机聊天缓存", "免费但绑定苹果硬件"],
        ],
        "steps": [
            ("两台设备分别安装 LocalSend（或临时用 PairDrop）", "电脑去 localsend.org 下载对应版本，手机在应用商店搜 LocalSend；如果对方电脑不方便装软件，直接两台设备浏览器同时打开 pairdrop.net 也能秒传。"),
            ("确认连在同一 Wi-Fi 并将 Windows 设为专用网络", "确保手机和电脑连在同一个路由器下；在 Windows「网络和 Internet」设置里把当前 Wi-Fi 改为「专用网络」，避免系统防火墙拦截局域网发现。"),
            ("首次启动放行防火墙 53317 端口", "Windows 首次弹出防火墙提示时务必勾选允许访问，LocalSend 会自动为每台设备分配一个水果/动物代号（如「红苹果」），一眼识别不需输 IP。"),
            ("一键勾选相册原图、文件夹或剪贴板文字满速发送", "在发送端选好视频、整个文件夹或直接粘贴一段长文字，点击目标设备昵称，接收端确认后立即跑满内网带宽直存本地。"),
        ],
        "tips": [
            "若公司 Wi-Fi 开启了「AP 隔离」导致搜不到设备，打开手机个人热点让电脑连上，再打开 LocalSend 照样不耗手机流量直接高速局域网互传！",
            "在 LocalSend 设置中可开启「快速保存」并指定固定接收文件夹，日常自己手机传电脑连确认弹窗都省了。",
            "如果需要给异地（不在同一 Wi-Fi）的朋友传 10GB 以内大文件，请直接换用下一篇推荐的 Wormhole。",
        ],
        "faqs": [
            ("LocalSend 传几十 G 视频会消耗手机流量吗？", "完全不会。LocalSend 走的是本地局域网直连，哪怕路由器拔掉宽带网线、手机没插 SIM 卡，只要在同一个 Wi-Fi 局域网下就能满速互传。"),
            ("为什么我的电脑搜不到手机？", "90% 是因为 Windows 防火墙拦截或路由器开启了 AP 隔离。先检查 Windows 网络配置是否为「专用网络」，或关闭电脑上的第三方安全软件局域网拦截即可解决。"),
            ("LocalSend 传文件安全吗？会被同 Wi-Fi 的别人看到吗？", "LocalSend 默认启用 HTTPS/TLS 局域网加密传输，且必须由接收端手动点同意（或设置 PIN 码）才会接收，同 Wi-Fi 旁人无法窃听或强行塞文件。"),
            ("iPhone 传 Live Photo 实况图给 Windows 怎么处理？", "LocalSend 会把实况照片拆分为无损原图和原始短片完整传到电脑，不会像社交软件那样把画质压缩得面目全非。"),
        ],
        "related": ["yuancheng-fa-10g-dawenjian", "shipin-wusun-yasuo-handbrake", "mianfei-wuguanggao-jieya"],
    },
    {
        "slug": "yuancheng-fa-10g-dawenjian",
        "en_slug": "free-wetransfer-10gb-alternative",
        "cat_key": "transfer",
        "category": "异地闪传",
        "tool_name": "Wormhole",
        "tool_url": "https://wormhole.app/",
        "paid_name": "限速网盘 / WeTransfer 收费版",
        "badge": "远程发10G大文件 · 免注册登录 · 端到端加密阅后即焚",
        "title": "2026 远程发10G大文件免费不限速：Wormhole 免登录端到端加密实测",
        "h1": "给异地客户发 10G 大文件怎么不限速？免注册免费神器 Wormhole 实战教程",
        "subtitle": "告别某网盘 100KB/s 龟速下载与强迫装客户端！打开网页直接拖入最高 10GB 文件，边传边下、浏览器端到端加密、24 小时自动销毁。",
        "meta_desc": "远程给外地同事或客户发 5G–10G 视频工程包，网盘限速又逼对方注册会员怎么办？实测免费无广告网页神器 Wormhole：免注册、不限速、端到端加密，附 5GB 分界避坑指南。",
        "keywords": "远程发10G大文件,免费不限速传大文件,免注册临时网盘,大文件在线传输工具,Wormhole怎么用,WeTransfer免费平替",
        "card_title": "远程发 10G 大文件不限速",
        "card_sub": "Wormhole：免注册免装软件、最高 10GB 加密边传边下、24h 自动销毁",
        "verdict": "给不在同一城市的人发几个 G 的剪辑工程、设计源文件或高清视频，Wormhole 是最体面的免费方案：双方都不用注册登录，点开链接直接跑满宽带，对方再也不会抱怨被网盘限速。",
        "compare_headers": ["对比项目", "Wormhole（推荐）", "国内常见免费网盘", "WeTransfer 免费版"],
        "compare_rows": [
            ["单次传输上限", "最高 10GB（5GB内云缓存，5–10GB P2P）", "非会员通常限 4GB 或禁止大文件直链", "免费版仅限 2GB"],
            ["注册与客户端要求", "双方均 0 注册、0 安装，纯网页即开即用", "强制双方登录并安装电脑/手机客户端", "发送方需邮箱验证"],
            ["下载速度", "不限速，跑满宽带下行带宽", "非会员普遍限速 100–300KB/s", "不限速"],
            ["隐私安全机制", "浏览器端到端加密（密钥不上传服务器）", "明文哈希审核，存在和谐失效风险", "传输加密但非端到端零知识"],
            ["过期与广告", "24 小时或按下载次数自动焚毁，0 广告", "长期占位且弹窗广告频发", "7 天过期，整屏商业背景广告"],
        ],
        "steps": [
            ("浏览器打开 wormhole.app 直接拖入文件", "无需注册任何账号，直接把压缩包、视频或整个文件夹拖进网页中央，支持单文件或多文件累计最大 10GB。"),
            ("牢记 5GB 黄金分界线，避免误关标签页", "5GB 以内的文件会自动加密暂存在云端 24 小时，你传完就可以放心关电脑；如果文件在 5GB 到 10GB 之间，系统会走实时 P2P 流式直传，此时请保持你的浏览器页面别关，直到对方下完。"),
            ("边传边下：立刻复制完整链接或二维码发给对方", "不用傻等 100% 上传完毕！拖入文件 2 秒后网页就会吐出专属链接和二维码，立刻发给微信或邮件里的收件人即可开始同步下载。"),
            ("对方点开链接本地自动解密并满速保存", "收件人点开网址后，浏览器会在本机内存自动完成解密并弹出保存，不弹窗、不逼装 App、不压缩画质。"),
        ],
        "tips": [
            "Wormhole 的解密密钥藏在分享链接 `#` 井号后面，如果只复制了前半段会导致对方无法解密，务必点页面上的「复制链接」按钮。",
            "如果发给对方的是一堆零散小文件，建议先用 7-Zip 打包成一个不压缩（仅存储模式）的 zip/7z 包再传，传输速度更快更稳。",
            "Wormhole 定位是「临时高速中转站」，到期即彻底销毁不可恢复，重要原件请务必在本地留好备份。",
        ],
        "faqs": [
            ("Wormhole 传 10GB 文件真的不要钱吗？", "完全免费，不需要绑定手机号、邮箱或信用卡，也没有任何隐藏付费墙。"),
            ("为什么发超过 5GB 的文件时页面提示不要关闭浏览器？", "因为 5GB 以下由官方加密服务器免费托管 24 小时；5GB 到 10GB 为了节省服务器成本改用 P2P 点对点加密流式传输，所以发送端网页必须在线直至接收完毕。"),
            ("用 Wormhole 传设计稿会被审查或压缩吗？", "不会。所有文件在离开你的浏览器前已经用 AES 加密成乱码，服务器连文件名和内容都看不见，收件方拿到的是逐字节一致的原文件。"),
            ("如果对方用手机打开 Wormhole 链接能直接下载吗？", "完全可以，电脑端生成二维码后手机微信扫码或自带浏览器打开即可直接保存原画视频和文档。"),
        ],
        "related": ["juyuwang-chuan-dawenjian", "mianfei-wuguanggao-jieya", "shipin-wusun-yasuo-handbrake"],
    },
    {
        "slug": "mianfei-wushuiyin-luping",
        "en_slug": "free-loom-screen-recorder-alternative",
        "cat_key": "media",
        "category": "影音录屏",
        "tool_name": "OBS Studio + ShareX",
        "tool_url": "https://obsproject.com/",
        "paid_name": "EV录屏 / Bandicam / Loom 会员",
        "badge": "免费无水印录屏 · 不限时长 · 硬件加速 60 帧",
        "title": "2026 免费无水印录屏软件推荐：OBS Studio 零广告 60帧超清录屏配置教程",
        "h1": "告别录屏大水印与 5 分钟收费限制：免费开源录屏神器 OBS Studio 实战配置",
        "subtitle": "全球主播和教程作者都在用的永久免费开源录屏工具，无水印、不限录制时长、支持显卡硬编码低占用与人声降噪，搭配 ShareX 截长图做动图。",
        "meta_desc": "录网课或做软件教程总被录屏软件打上硕大水印、超过几分钟就逼充会员？实测永久免费开源的 OBS Studio 录屏配置（含 MKV 防断电坏档与显卡加速参数）。",
        "keywords": "免费无水印录屏,电脑录屏软件免费无水印,OBS录屏参数设置,不限时长录屏神器,Bandicam免费平替,ShareX截长图",
        "card_title": "免费无水印不限时长录屏",
        "card_sub": "OBS Studio + ShareX：60fps 硬件加速、MKV 防崩档与人声降噪完整指南",
        "verdict": "不要再花冤枉钱买几十块一个月的录屏会员了！OBS Studio 完全免费开源，画质远超收费录屏工具；日常只需要录个 10 秒小动图或滚动截长图时，再顺手配一个同样开源免费的 ShareX，直接毕业。",
        "compare_headers": ["对比项目", "OBS Studio（推荐）", "国产收费录屏软件", "Bandicam / Loom 免费版"],
        "compare_rows": [
            ["水印与时长限制", "0 水印、不限时长、不限 4K/60fps", "免费版强制加角标或限录 2–3 分钟", "Bandicam 有顶部水印，Loom 限 5 分钟"],
            ["收费模式", "100% 开源免费（个人与商用免费）", "会员年费 ¥68–¥198 且套路续费", "买断 $39+ 或按月订阅 $15/月"],
            ["显卡硬件加速", "原生支持 NVENC / AMD AMF / Intel QSV", "部分免费版锁定低帧率软编码", "基础支持"],
            ["防断电坏档机制", "支持录制 MKV 结束后 1 秒自动转 MP4", "直接录 MP4，电脑死机整段作废", "死机易损坏录像文件"],
            ["麦克风降噪", "内置 RNNoise AI 降噪滤镜免费用", "多为会员专属功能", "基础降噪"],
        ],
        "steps": [
            ("从官网下载正版 OBS，首次启动选「仅用于录制」", "前往 obsproject.com 获取官方安装包。首次打开弹出「自动配置向导」时选择「仅针对录制进行优化」，软件会自动检测你的显卡和分辨率给出最优基准。"),
            ("必改防坑神设置：格式选 MKV 并开启自动封装 MP4", "进入「设置 -> 输出 -> 录像」，把录像格式改为 Matroska (.mkv)，同时在「设置 -> 高级 -> 录像」勾选「自动封装为 MP4」。这样就算录 2 小时突然停电，视频也完好无损，正常停止后 1 秒自动生成 MP4。"),
            ("切换显卡硬件编码，录 60 帧也不卡顿", "在「输出 -> 视频编码器」中，N 卡选 NVIDIA NVENC H.264，A 卡选 AMD HW H.264，核显选 QuickSync H.264；码率控制选 CQP（数值 18–22 之间，画质极清晰且体积合理）。"),
            ("给麦克风加上免费 AI 降噪滤镜", "在底部「混音器 -> 麦克风」点齿轮选「滤镜」，新增「噪声抑制」并选 RNNoise（质量更好），瞬间干掉电脑风扇声和空调底噪。"),
        ],
        "tips": [
            "录完发现画面黑屏？90% 是因为笔记本双显卡切换或浏览器开启了硬件加速，右键「显示器采集」把采集方式改成「Windows 10 (1903 及更高版本)」即可秒解。",
            "不想每次手动切界面点开始/停止？在「设置 -> 热键」给开始录制和停止录制绑上 F9 / F10，录完直接进文件夹拿 MP4。",
            "日常需要录几秒钟的 GIF 动图发群里或滚动截长网页，装个开源免费的 ShareX（getsharex.com）比开 OBS 更轻快。",
        ],
        "faqs": [
            ("OBS Studio 看着很复杂，新手能学会吗？", "完全能，其实录屏只需要 3 步：点左下角「来源」加号添加「显示器采集」，点右下角「开始录制」，录完点「停止录制」，其余直播推流按钮全不用管。"),
            ("OBS 录出来的视频体积太大怎么办？", "把码率控制改成 CQP 且数值调到 22–24 即可显著减小体积；如果已经录完很大，可以直接丢进开源神器 HandBrake 压小 70% 且肉眼看不出画质损失。"),
            ("OBS 能只录某一个软件窗口、不录弹窗消息吗？", "可以。在「来源」里选「窗口采集」而不是「显示器采集」，这样即使录制中途弹出了微信消息也不会被录进画面。"),
            ("OBS 支持录制系统声音（比如网课原声）吗？", "默认就支持！在混音器里能看到「桌面音频」音量条在跳动就说明正在同步录制电脑内录声音。"),
        ],
        "related": ["shipin-wusun-yasuo-handbrake", "juyuwang-chuan-dawenjian", "yuancheng-fa-10g-dawenjian"],
    },
    {
        "slug": "mianfei-wuguanggao-jieya",
        "en_slug": "free-winrar-no-ads-alternative",
        "cat_key": "windows",
        "category": "装机必备",
        "tool_name": "7-Zip / NanaZip",
        "tool_url": "https://www.7-zip.org/",
        "paid_name": "2345好压 / WinRAR 弹窗版",
        "badge": "免费无广告解压缩 · 仅 1.5MB · 零弹窗零捆绑",
        "title": "2026 免费无广告解压缩软件推荐：7-Zip 与 NanaZip 彻底告别好压和 WinRAR 弹窗",
        "h1": "装机第一件事：用免费无广告解压缩神器 7-Zip 彻底卸载流氓压缩软件",
        "subtitle": "仅 1.5MB 的全球顶级开源压缩工具，通吃 ZIP/RAR/7Z/TAR/ISO 全格式，0 弹窗、0 首页广告、支持军工级 AES-256 加密。",
        "meta_desc": "被好压、快压满屏右下角广告烦透了，WinRAR 天天弹窗催买许可？实测永久免费开源的 7-Zip（以及 Win11 现代版 NanaZip），附右键菜单精简与防乱码设置。",
        "keywords": "免费无广告解压缩,电脑压缩软件推荐无广告,7-Zip官方下载教程,NanaZip Win11,WinRAR免费替代,告别好压广告",
        "card_title": "免费无广告解压缩神器",
        "card_sub": "7-Zip & NanaZip：1.5MB 开源零弹窗、通吃 RAR/ZIP/7Z 与高强度加密",
        "verdict": "电脑装完系统千万别碰国产广告压缩软件！Windows 10 直接装 1.5MB 的 7-Zip，Windows 11 直接在微软商店搜基于 7-Zip 打造的免费开源版 NanaZip（原生适配 Win11 新右键菜单），终身零弹窗。",
        "compare_headers": ["对比项目", "7-Zip / NanaZip（推荐）", "2345好压 / 快压等", "WinRAR 评估版"],
        "compare_rows": [
            ["广告与捆绑", "100% 开源、0 广告、0 后台推广", "右下角新闻弹窗、篡改图标与捆绑全家桶", "40 天后每次打开弹窗提醒购买"],
            ["收费情况", "个人与企业商用均永久免费", "免费但以高频广告变现", "商业授权付费买断"],
            ["格式兼容性", "解压 RAR/ZIP/7Z/ISO/TAR/WIM 等 30+ 格式", "常见格式，部分新版算法兼容差", "支持 RAR/ZIP/7Z 等"],
            ["压缩率与加密", "7z 格式压缩率行业领先，支持 AES-256 加密文件名", "常规压缩率", "RAR5 压缩率高，支持恢复记录"],
            ["安装包体积", "仅 1.5MB，秒装秒开", "50MB+ 附带常驻升级服务", "约 3.5MB"],
        ],
        "steps": [
            ("按系统版本二选一：Win10 选 7-Zip，Win11 选 NanaZip", "Windows 10 用户直接访问 7-zip.org 下载 64-bit x64 官方安装包；Windows 11 用户建议直接在 Microsoft Store 搜免费开源的 NanaZip，不用多点「显示更多选项」。"),
            ("一键关联常见压缩格式", "以管理员身份打开 7-Zip File Manager，点顶部菜单「工具 -> 选项 -> 系统」，点击「+」号全选关联 zip、rar、7z、tar、gz 等常用后缀。"),
            ("精简右键菜单，保持桌面清爽", "在「选项 -> 7-Zip」里勾选「层叠右键菜单」，只保留「解压到当前文件夹」「解压到 文件夹名\\」「添加到压缩包」这 3 项最常用的，右键菜单瞬间利落。"),
            ("加密发敏感资料：勾选「加密文件名」更安全", "右键选择「添加到压缩包」，压缩格式选 7z，输入密码后务必顺手勾选「加密文件名」，这样别人没密码连里面装了几个文件、叫什么名字都看不到。"),
        ],
        "tips": [
            "别在搜索引擎里乱点带「广告」标记的「7-Zip中文网」假冒站，真官网只有朴素的白底黑字页面 7-zip.org。",
            "解压超大的多卷压缩包（如 part1.rar / part2.rar 或 .7z.001），只需右键第一个分卷点解压，7-Zip 会自动按顺序合并其余分卷。",
            "给不太懂电脑的同事发压缩包时，格式尽量选兼容性最广的 ZIP；自己长期归档省硬盘空间时，选 7z（LZMA2 极限压缩）通常能比 ZIP 多省 20%–35% 空间。",
        ],
        "faqs": [
            ("7-Zip 能解压 RAR 格式的文件吗？", "完全可以！7-Zip 原生支持解压包括最新版 RAR5 在内的几乎所有压缩包格式，只是不能新建 .rar 格式（新建用更通用免费的 .zip 或压缩率更高的 .7z 即可）。"),
            ("为什么我在 Win11 里装了 7-Zip 右键看不到它？", "因为 Win11 默认折叠了经典右键菜单，需要点最下面「显示更多选项」才看得到。如果嫌麻烦，直接换装微软商店里的免费开源分支 NanaZip，就能直接出现在一级右键菜单里。"),
            ("7-Zip 的界面看起来很复古，是不是早就停止维护了？", "恰恰相反，7-Zip 一直保持高频活跃更新和安全漏洞修复。界面极简正是它仅 1.5MB 却极速稳定、零内存浪费的原因。"),
            ("用 7-Zip 解压出现中文文件名乱码怎么办？", "这是因为压缩包在日文/繁体或老旧系统下用非 UTF-8 编码打包。可在命令行加参数 `-mcp=936` 指定简体中文代码页解压，或在最新版 7-Zip 中直接更新版本通常即可自动识别。"),
        ],
        "related": ["c-pan-qingli-shenqi", "diannao-miaosou-wenjian-everything", "yuancheng-fa-10g-dawenjian"],
    },
    {
        "slug": "mianfei-yuancheng-zhuomian-rustdesk",
        "en_slug": "free-teamviewer-alternative-rustdesk",
        "cat_key": "remote",
        "category": "远程桌面",
        "tool_name": "RustDesk",
        "tool_url": "https://rustdesk.com/",
        "paid_name": "向日葵 / ToDesk / TeamViewer 会员",
        "badge": "免费不限速远程桌面 · Rust 开源 · 不误判商用",
        "title": "2026 免费不限速远程桌面 RustDesk 实测：告别向日葵限速与 TeamViewer 断连",
        "h1": "告别向日葵 300KB/s 限速与 ToDesk 限时：开源免费远程桌面 RustDesk 实战指南",
        "subtitle": "Rust 语言编写的跨平台开源远控神器，局域网直连毫秒级无损画质，跨网支持端到端加密且不误判商用断连，进阶玩家还能 5 分钟自建独享高速中继。",
        "meta_desc": "向日葵免费版限速糊成马赛克、ToDesk 免费时长缩水、TeamViewer 动不动判定商用断连？实测免费开源远程桌面 RustDesk，附局域网直连、手机控电脑与自建中继避坑教程。",
        "keywords": "免费不限速远程桌面RustDesk,向日葵免费平替,ToDesk替代软件,TeamViewer免费替代,RustDesk下载配置教程,开源远程控制",
        "card_title": "免费不限速远程桌面 RustDesk",
        "card_sub": "RustDesk：开源不限帧率、不误判商用、支持局域网直连与自建私有中继",
        "verdict": "远程帮家人修电脑、在家连公司主力机，RustDesk 是目前最稳的免费开源解：全平台互通、零广告弹窗、绝不乱扣「疑似商业用途」帽子；如果追求跨省 4K 60 帧丝滑体验，花几十块钱年付小鸡自建中继更是彻底自由。",
        "compare_headers": ["对比项目", "RustDesk（推荐）", "向日葵 / ToDesk 免费版", "TeamViewer 免费版"],
        "compare_rows": [
            ["免费版画质与限速", "不人为锁画质，局域网与自建满速 60fps", "限速 300KB/s 模糊卡顿，限制连接次数/时长", "极易误判商用强制 1 分钟断开"],
            ["广告与隐私", "100% 开源、0 广告、端到端加密", "客户端弹窗多、强推会员套餐", "强制登录账号，商业风控极严"],
            ["跨平台支持", "Win / Mac / Linux / Android / iOS / Web", "全平台支持", "全平台支持"],
            ["局域网 IP 直连", "原生支持，局域网零延迟 0 流量消耗", "需走云端认证或付费解锁", "默认关闭需繁琐配置"],
            ["私有化自建中继", "官方开源免费提供中继程序，5 分钟部署", "仅高价企业版支持", "不支持个人私有部署"],
        ],
        "steps": [
            ("从官方 GitHub 或官网下载全平台客户端", "前往 rustdesk.com 或 GitHub Releases 下载对应 Windows/Mac/安卓安装包，注意避开国内搜索排前面的山寨收费下载站。"),
            ("开启「固定密码」与「系统服务」，支持无人值守", "在被控电脑安装后，点「设置 -> 安全」设置一个高强度固定访问密码并开启「允许开机自启」，这样电脑重启后也能直接远程唤醒操控。"),
            ("同局域网直接开启 IP 直连，享受零延迟满画质", "在家或办公室同一内网下，在「设置 -> 安全」勾选「启用直接 IP 访问」，主控端直接输入被控端内网 IP（如 192.168.1.20），画面丝滑如坐在本机前。"),
            ("公网跨城卡顿时：2 分钟填入自建中继 Key 瞬间起飞", "若免费公共中继高峰期略慢，只需在任意一台便宜的国内/香港轻量云服务器跑起官方 Docker 镜像 hbbs/hbbr，把服务器 IP 和 Key 填进「设置 -> 网络 -> ID/中继服务器」，即可永久独享满带宽。"),
        ],
        "tips": [
            "千万不要把被控端密码设成 123456 这类弱口令，建议开启「同时使用随机密码和固定密码」或启用 2FA 双重验证。",
            "安卓手机控制 Windows 电脑时，可以把操控模式切换为「触控板模式」，精准点小按钮比直接点屏幕舒服得多。",
            "如果只是给长辈临时修一次电脑，甚至不用安装 RustDesk，下载绿色版双击直接运行报 ID 和一次性密码，修完关掉即退出。",
        ],
        "faqs": [
            ("RustDesk 不自建服务器能直接免费用吗？", "可以直接免费用！RustDesk 官方内置了免费公共中继服务器，下载安装好输入对方 ID 和密码就能连。自建服务器只是给高频远程办公用户的进阶加速选项。"),
            ("RustDesk 会像 TeamViewer 一样用几次就提示商用断开吗？", "完全不会。RustDesk 是开源项目，没有所谓的商用行为风控拦截，个人和团队都能放心长期用。"),
            ("用 RustDesk 远程打游戏流畅吗？", "日常办公、写代码、看股票完全流畅；如果是同局域网内玩 3A 高帧率动作游戏，更推荐专门针对游戏串流优化的开源组合 Sunshine + Moonlight。"),
            ("RustDesk 怎么在两台电脑之间传文件？", "连接界面点「传输文件」按钮即可双栏拖拽互传，不限文件类型和体积。"),
        ],
        "related": ["juyuwang-chuan-dawenjian", "yuancheng-fa-10g-dawenjian", "mima-guanliqi-bitwarden"],
    },
    {
        "slug": "mianfei-bangong-ruanjian-libreoffice",
        "en_slug": "free-microsoft-office-alternative",
        "cat_key": "office",
        "category": "文档办公",
        "tool_name": "LibreOffice & ONLYOFFICE",
        "tool_url": "https://www.libreoffice.org/",
        "paid_name": "Microsoft 365 / WPS 超级会员",
        "badge": "免费开源办公软件 · 零广告零会员 · 纯本地离线",
        "title": "2026 免费开源办公软件推荐：LibreOffice 与 ONLYOFFICE 实测对比 WPS 会员",
        "h1": "WPS 到期弹广告、Office 订阅贵？免费开源办公软件 LibreOffice 完整替代指南",
        "subtitle": "零广告、零云盘绑架、彻底离线读写 Word/Excel/PPT！深入对比老牌开源霸主 LibreOffice 与界面更接近微软的 ONLYOFFICE。",
        "meta_desc": "WPS 云空间满还天天弹窗推会员、Microsoft 365 年费太贵？实测两款真正永久免费开源的本地办公套件 LibreOffice 与 ONLYOFFICE，附中文排版防错位设置。",
        "keywords": "免费开源办公软件LibreOffice,WPS免费无广告替代,Office免费平替软件,ONLYOFFICE下载,免费Word Excel PPT软件",
        "card_title": "免费开源办公软件 LibreOffice",
        "card_sub": "LibreOffice & ONLYOFFICE：零广告离线读写 Word/Excel/PPT，告别订阅弹窗",
        "verdict": "日常写文档、做表格、算公式，LibreOffice 胜在体量轻、功能极深且完全断网可用；如果你经常要和用微软 Office 的同事互传复杂 DOCX/PPTX 文件，可以同时装上开源的 ONLYOFFICE 桌面版，排版还原度高达 98%。",
        "compare_headers": ["对比项目", "LibreOffice（推荐）", "ONLYOFFICE Desktop", "WPS / Microsoft 365"],
        "compare_rows": [
            ["费用与授权", "100% 开源永久免费（商用免费）", "桌面端开源免费（无广告）", "WPS 会员 ¥148+/年；M365 ¥398+/年"],
            ["广告与云绑架", "0 广告、纯本地文件、不逼登账号", "0 广告、默认本地离线编辑", "WPS 弹窗与稻壳会员多；M365 强推 OneDrive"],
            ["DOCX/XLSX 排版还原", "常规文档优秀，极复杂排版偶有微调", "原生基于 OOXML，与微软排版高度一致", "原生标准"],
            ["大型表格与公式", "Calc 支持百万行数据与丰富科研公式", "日常财务/数据透视表足够流畅", "Excel 功能最全"],
            ["PDF 导出与编辑", "一键无水印导出 PDF，Draw 可直接改 PDF", "免费无水印导出 PDF", "WPS 转 PDF 等功能需开会员"],
        ],
        "steps": [
            ("按场景选型并认准官方站点下载", "重度文字/表格处理且追求极致离线纯净，去 libreoffice.org 下最新正式版（Fresh/Still 均可）；更习惯现代标签页和微软 Ribbon 界面，去 onlyoffice.com 下 Desktop Editors。"),
            ("必做防坑配置：把默认保存格式改为 DOCX / XLSX", "打开 LibreOffice，进入「工具 -> 选项 -> 加载/保存 -> 常规」，把文本文档默认保存改为 Word 2010–365 (.docx)，电子表格改为 Excel (.xlsx)，这样发给同事不会因为 .odt 后缀打不开。"),
            ("开启「选项卡式」现代工具栏界面", "觉得默认菜单像老版 Office？点击顶部「视图 -> 用户界面」，选中「选项卡式」并应用到全部组件，界面立刻变得像现代 Word/Excel 一样顺手。"),
            ("装齐中文字体包，杜绝跨电脑排版跑偏", "如果用 Linux 或精简版系统，记得把常用的宋体、黑体、微软雅黑或开源免费的思源黑体/思源宋体装进系统字体库，导出的 PDF 与 Word 就能丝毫不差。"),
        ],
        "tips": [
            "LibreOffice 自带的 Draw 组件能直接打开 PDF 文件修改错别字和替换图片，应急改个报价单数字超级好用。",
            "表格里处理几万行电商 CSV 对账单时，LibreOffice Calc 打开时可以手动选 UTF-8 编码，彻底杜绝 Excel 直接双击打开中文乱码的顽疾！",
            "重要合同发给外部客户前，统一用内置功能免费「导出为 PDF」，不管对方装了什么办公软件排版都 100% 不变。",
        ],
        "faqs": [
            ("LibreOffice 打开公司同事发的 Word 和 Excel 会乱码吗？", "不会乱码，文字、表格和常规公式都能正常打开。唯一要注意的是如果对方用了冷门付费字体，本机没有安装时会替换成默认字体导致换行略有变化。"),
            ("LibreOffice 和 ONLYOFFICE 我该选哪一个？", "处理超大 CSV、写长篇学术文档、彻底开源极客风选 LibreOffice；追求打开就像微软 Office、和团队高频互传复杂 PPT/Word 选 ONLYOFFICE，两者都是免费无广告，甚至可以同时装。"),
            ("WPS 到期后旧文档会被锁死吗？", "本地硬盘上的文档不会被锁，只要把存在 WPS 云里的文件提前下载到本地硬盘，用 LibreOffice 或 ONLYOFFICE 随时可以免费打开编辑。"),
            ("LibreOffice 可以在公司商业办公使用吗？", "完全可以！LibreOffice 采用 MPLv2 开源协议，企业免费批量装机办公完全合法合规，不存在版权律师函风险。"),
        ],
        "related": ["pdf-qushuiyin-hebing", "bendi-shuanglian-biji-obsidian", "diannao-miaosou-wenjian-everything"],
    },
    {
        "slug": "bendi-shuanglian-biji-obsidian",
        "en_slug": "free-microsoft-office-alternative",
        "cat_key": "office",
        "category": "知识管理",
        "tool_name": "Obsidian",
        "tool_url": "https://obsidian.md/",
        "paid_name": "Notion / 印象笔记 / 语雀会员",
        "badge": "免费本地双链笔记 · 纯 Markdown · 永不丢失数据",
        "title": "2026 免费本地双链笔记 Obsidian 实测：告别印象笔记弹窗与云端笔记涨价",
        "h1": "笔记存自己硬盘才最安心：免费本地双链笔记神器 Obsidian 避坑上手指南",
        "subtitle": "所有笔记都是你硬盘里普普通通的 Markdown 文本文件！断网毫秒秒开、自带知识图谱与双向链接，告别云笔记会员涨价、限设备与删文焦虑。",
        "meta_desc": "印象笔记广告满天飞、语雀免费额度缩水、Notion 国内加载慢？实测永久免费（个人/商用已全免费）的本地双链笔记神器 Obsidian，附 4 步零折腾上手与免费同步方案。",
        "keywords": "免费本地双链笔记Obsidian,本地笔记软件推荐免费,Obsidian入门教程,印象笔记免费平替,Markdown笔记神器,知识库管理",
        "card_title": "免费本地双链笔记 Obsidian",
        "card_sub": "Obsidian：纯本地 Markdown 永不丢数据，双链图谱与免费多端同步实战",
        "verdict": "笔记是你的数字大脑，绝不该被锁在某家随时可能涨价或倒闭的云厂商格式里。Obsidian 不仅个人和商用已全面免费，而且所有内容都是本机纯 `.md` 文件，哪怕十年后软件不在了，你的笔记依然能用任何记事本直接打开。",
        "compare_headers": ["对比项目", "Obsidian（推荐）", "印象笔记 / 语雀", "Notion 免费版"],
        "compare_rows": [
            ["数据所有权与格式", "100% 本地纯 Markdown 文件，完全归你", "私有云端数据库，导出迁移困难", "强依赖海外云端，离线体验弱"],
            ["收费与广告", "全功能软件免费（个人与商用均免费），0 广告", "免费版限设备/流量，频繁弹窗催会员", "个人免费但 AI 与协作付费"],
            ["打开与搜索速度", "纯本地秒开，万篇笔记毫秒级全文检索", "启动较慢，弱网易转圈", "国内直连访问较慢"],
            ["双链与知识图谱", "原生双向链接 [[笔记名]] + 动态关系图谱", "仅基础文件夹/标签分类", "支持页面关联但无关系图谱"],
            ["插件生态", "1800+ 免费开源社区插件（看板/日程/白板）", "封闭生态不可扩展", "依赖第三方集成"],
        ],
        "steps": [
            ("安装 Obsidian 并新建一个普通文件夹作为「仓库」", "前往 obsidian.md 下载全平台客户端，启动后选择「创建新仓库」，把路径放在 D 盘或你习惯的云盘同步目录里——这个普通文件夹就是你的全部知识库。"),
            ("只记 3 个基础语法，5 分钟直接开写", "新手千万别一上来折腾几百个插件！先记住 `# ` 是一级标题、`- ` 是列表、`[[另一篇笔记]]` 是双向链接，配合快捷键 Ctrl+O 秒搜跳转，写作效率立刻翻倍。"),
            ("善用内置「白板 (Canvas)」梳理复杂项目", "左侧栏点击「新建白板」，可以把零散的笔记、网页链接、截图和思维导图直接拖到一块无限大画布上连线，做选题策划或复盘极其直观。"),
            ("选一套免费顺手的多端同步方案", "预算充足可直接订阅官方 Sync；想 0 元白嫖同步，电脑之间用 Syncthing 局域网/跨网直同步，或配合 Git / iCloud / 坚果云 WebDAV（配合 Remotely Save 插件）即可全端免费同步。"),
        ],
        "tips": [
            "新手最大坑就是「沉迷美化主题和装 50 个插件，结果一篇正经笔记没写」。前 30 天建议零插件裸奔，遇到真实痛点再按需装 2–3 个插件。",
            "务必在「设置 -> 文件与链接」里把「附件默认存放路径」设为指定子文件夹（如 `assets/`），否则截图全散落在根目录会显得很乱。",
            "Obsidian 自带「本地快照 / 文件恢复」核心插件，哪怕手滑误删了一大段文字，也能一键回溯历史版本。",
        ],
        "faqs": [
            ("Obsidian 现在个人和公司商用都免费吗？", "是的！Obsidian 官方已经宣布取消商业许可收费，无论是个人学习还是公司日常办公使用，软件本体全部永久免费，仅官方云同步和发布网页服务按需收费。"),
            ("不会 Markdown 语法能用 Obsidian 吗？", "完全可以！Obsidian 默认开启「实时阅览」模式，你可以直接用 Ctrl+B 加粗、拖入图片自动排版，跟用普通文档软件几乎没区别。"),
            ("以前在印象笔记或 Notion 写的几百篇笔记怎么迁过来？", "Obsidian 官方自带免费的 Importer 导入插件，支持一键导入 Notion、Evernote（印象笔记）、OneNote、HTML 与 Markdown 压缩包。"),
            ("手机端用 Obsidian 方便吗？", "官方提供免费 iOS 和 Android 客户端，搭配 iCloud（苹果生态）或 Remotely Save 插件（安卓/跨平台）就能随时在手机上查笔记和随手记灵感。"),
        ],
        "related": ["mianfei-bangong-ruanjian-libreoffice", "diannao-miaosou-wenjian-everything", "mima-guanliqi-bitwarden"],
    },
    {
        "slug": "diannao-miaosou-wenjian-everything",
        "en_slug": "free-windows-search-alternative",
        "cat_key": "windows",
        "category": "效率提速",
        "tool_name": "Everything",
        "tool_url": "https://www.voidtools.com/",
        "paid_name": "Windows 自带龟速搜索 / Listary 付费版",
        "badge": "电脑秒搜文件 · 0.01 秒出结果 · 仅占几 MB 内存",
        "title": "2026 电脑秒搜文件神器 Everything 教程：0.01 秒找全盘文件（附高级语法）",
        "h1": "受够 Windows 搜个文件转圈半小时？免费神器 Everything 0.01 秒全盘直达",
        "subtitle": "装机必装第一效率工具！直接读取硬盘文件表，100 万个文件里搜合同、PPT、照片打字即出结果，永远告别「正在处理...」绿条。",
        "meta_desc": "Windows 自带搜索慢如蜗牛还老搜不到刚保存的文件？实测永久免费无广告的电脑秒搜神器 Everything，0.01 秒瞬间定位全盘文件，附 5 条打工人必备高阶搜索语法。",
        "keywords": "电脑秒搜文件Everything,Windows搜索文件太慢怎么办,Everything下载使用教程,快速找文件神器,Everything高级搜索语法",
        "card_title": "电脑秒搜文件 Everything",
        "card_sub": "Everything：0.01 秒全盘瞬时定位文件，附打工人必备高级搜索语法速查",
        "verdict": "只要你用 Windows 电脑，Everything 就是绝对不可替代的免费神装：安装只要 3 秒、后台内存不到 20MB，刚敲完两个字结果已经列在眼前，每天帮你省下大量翻文件夹的烦躁时间。",
        "compare_headers": ["对比项目", "Everything（推荐）", "Windows 自带搜索", "Listary Pro 付费版"],
        "compare_rows": [
            ["百万文件搜索耗时", "0.01 秒（边打字边实时出结果）", "几十秒到数分钟（常漏搜）", "毫秒级（依赖索引）"],
            ["收费与广告", "个人与商用均永久免费、0 广告", "系统内置免费但夹带网页搜索推广", "高级功能需付费 $19.95+"],
            ["后台内存与 CPU", "极轻（约 15–30MB 内存，几乎 0 CPU）", "SearchIndexer 常突发吃满磁盘", "中等占用"],
            ["高级筛选语法", "原生支持按后缀、体积、修改日期、路径组合", "语法繁琐且响应迟缓", "侧重快速启动与路径跳转"],
            ["安装体积", "不到 2MB，提供免安装绿色版", "系统内置", "约 15MB"],
        ],
        "steps": [
            ("认准官方唯一网站下载，避开国内假冒下载器", "直接访问 voidtools.com，点击下载「安装版 64 位」或便携绿色版，全程无任何广告插件，安装时勾选「安装 Everything 服务」（避免每次开机弹管理员确认框）。"),
            ("绑定全局呼出快捷键，任何界面一秒召唤", "打开 Everything，点「工具 -> 选项 -> 快捷键」，给「显示窗口快捷键」绑定一个顺手的组合（例如 Alt+Space 或 Ctrl+Alt+F），从此在微信发文件或写报告时一秒呼出找文件。"),
            ("掌握 4 条打工人封神搜索语法", "空格代表「并且」，比如搜 `合同 pdf` 找带合同的 PDF；搜 `ext:xlsx;docx 2026` 只看表格和文档；搜 `size:>100mb` 瞬间揪出所有超 100MB 大文件；搜 `dm:today` 秒看今天改过的所有文件。"),
            ("配合「结果拖拽」直接扔进微信或浏览器上传", "在 Everything 搜到文件后根本不用打开所在文件夹，直接用鼠标按住搜索结果往微信聊天框或网页上传框里一拖，直接发送成功！"),
        ],
        "tips": [
            "遇到忘了名字只记得部分字的文档，用 `ext:docx 关键词` 配合 `dm:thisweek`（本周修改），3 秒内必能找回。",
            "如果想连同「文档内部正文内容」一起搜，可以在搜索框加 `content:关键词`（建议先用路径或后缀缩小范围，避免全盘扫正文耗时过长）。",
            "如果插了 FAT32/exFAT 格式的 U 盘或移动硬盘没搜出来，进「选项 -> 索引 -> 文件夹」手动把 U 盘盘符加进去即可同步秒搜。",
        ],
        "faqs": [
            ("Everything 一直开在后台会拖慢电脑或伤固态硬盘吗？", "完全不会！它只监听 Windows 系统自带的 USN 日志变更，平时 CPU 占用基本是 0%，对固态硬盘没有任何额外写入损耗。"),
            ("Everything 支持搜索电脑里的局域网共享文件夹吗？", "支持。在「工具 -> 选项 -> 索引 -> 文件夹」里点添加，输入局域网共享路径（如 `\\\\192.168.1.10\\共享`）并设置定时更新即可。"),
            ("为什么我搜不到刚下载的微信文件？", "检查一下 Everything 顶部菜单「搜索」里是否不小心勾了「区分大小写」或「全字匹配」，把多余勾选取消即可恢复正常。"),
            ("有支持 Everything 深色模式和预览图片的版本吗？", "官网论坛正在公测的 Everything 1.5 Alpha 已经原生支持深色主题、右侧预览窗格和更强大的属性索引，老玩家强烈推荐尝鲜。"),
        ],
        "related": ["c-pan-qingli-shenqi", "bendi-shuanglian-biji-obsidian", "mianfei-wuguanggao-jieya"],
    },
    {
        "slug": "shipin-wusun-yasuo-handbrake",
        "en_slug": "free-video-compressor-handbrake",
        "cat_key": "media",
        "category": "视频压缩",
        "tool_name": "HandBrake",
        "tool_url": "https://handbrake.fr/",
        "paid_name": "迅捷视频压缩 / 格式工厂广告版",
        "badge": "免费视频无损压缩 · 体积直降 70% · 零水印批量队列",
        "title": "2026 免费视频无损压缩神器 HandBrake 教程：1GB 视频压到 200MB 肉眼无损",
        "h1": "手机拍的视频太大发不出去？免费开源视频无损压缩神器 HandBrake 实操参数",
        "subtitle": "告别收费压缩软件的时长限制与水印！HandBrake 开源免费、批量排队转码、支持硬件加速，1GB 原片轻松压到 200MB 且肉眼看不出画质下降。",
        "meta_desc": "微信发视频超过限制、网站上传视频卡半天，收费压缩工具动不动要开会员？实测开源免费视频压缩神器 HandBrake，附肉眼无损 RF 参数推荐与批量压缩防坑步骤。",
        "keywords": "免费视频无损压缩HandBrake,视频压缩软件免费无水印,大视频变小不降画质,HandBrake中文参数设置,格式工厂无广告替代",
        "card_title": "免费视频无损压缩 HandBrake",
        "card_sub": "HandBrake：开源零水印、肉眼无损直降 70% 体积与批量队列参数教程",
        "verdict": "不管是 iPhone 拍的 4K 原片、OBS 录的几 G 教程，还是老旧格式转 MP4，HandBrake 都是目前最靠谱的永久免费方案：0 水印、0 时长限制、支持一次拖入几十个视频通宵自动排队压完。",
        "compare_headers": ["对比项目", "HandBrake（推荐）", "某迅捷/万兴视频压缩", "在线免费压缩网站"],
        "compare_rows": [
            ["费用与水印", "100% 开源永久免费、0 水印、0 广告", "免费版限 100MB 或强制加硕大水印", "通常限 500MB 以内且排队慢"],
            ["画质与压缩比", "专业 RF 恒定质量算法，体积常减 60–80%", "黑盒压缩，容易把画面压糊", "画质损失明显"],
            ["隐私与速度", "100% 本机 CPU/显卡运算，无需上传", "本地运算但弹窗广告多", "需上传几百兆到服务器，极慢且有泄露风险"],
            ["批量处理能力", "原生支持整个文件夹批量加入队列", "批量功能通常锁定为会员专属", "不支持大批量"],
            ["跨平台支持", "Windows / macOS / Linux 全支持", "主要限 Windows/Mac", "仅网页"],
        ],
        "steps": [
            ("从官网获取正版中文版并拖入视频", "访问 handbrake.fr 下载官方安装包（内置简体中文界面），打开后直接把单个视频或整个文件夹拖进主窗口。"),
            ("选好黄金预设，勾选「网络优化」", "在顶部「预设」里选 `General -> Fast 1080p30`（或 `HQ 1080p30 Surround`）；摘要页把格式设为 MP4，务必勾选「网络优化 (Web Optimized)」，发到网页或微信里能实现秒开秒播。"),
            ("设置肉眼无损核心参数：恒定质量 RF 22–24", "切到「视频」标签页，编码器选 H.264 (x264) 兼容性最好，追求更小体积选 H.265 (x265)；右侧「恒定质量 (RF)」拉到 22（高画质）到 24（小体积），数值越小画质越高，切忌盲目拉到 0 否则文件反而变大。"),
            ("一键批量加入队列，全自动压完自动收工", "如果一次要压十几个视频，点顶部「添加到队列 -> 添加全部」，然后点「开始队列」，就能去忙别的事，HandBrake 会在后台把整批视频稳稳压好。"),
        ],
        "tips": [
            "电脑有独立显卡的话，可以把编码器换成 H.264 (NVEnc / AMF / QSV) 提速 5 倍；但注意相同体积下 CPU 软编（x264/x265）的画质通常比显卡硬编更细腻。",
            "如果只需要把视频尺寸从 4K 降到 1080P 发手机看，在「尺寸」页把分辨率上限设为 1920x1080，体积立刻再砍一半以上。",
            "遇到视频本身没问题只是格式手机播不了（比如 MKV 转 MP4），不需要重新压缩，用 OBS 的「封装录像」或 FFmpeg 无损换壳 2 秒搞定。",
        ],
        "faqs": [
            ("为什么我用 HandBrake 压完视频反而比原来更大了？", "99% 是因为把 RF（恒定质量）拉得太低（比如 10–15），或者原视频本身已经是极低码率压缩过的。日常推荐把 RF 设在 22–26 之间，既清晰又省空间。"),
            ("HandBrake 压视频时电脑风扇呼呼转正常吗？", "非常正常！视频转码属于重度计算任务，CPU 跑满说明软件正在全力干活。如果希望后台边压边流畅办公，可在菜单里把进程优先级调低或改用显卡硬件编码。"),
            ("HandBrake 能把外挂字幕（SRT/ASS）硬烧录进视频里吗？", "可以！在「字幕」标签页导入你的 `.srt` 或 `.ass` 字幕文件，勾选右侧的「烧录 (Burn In)」就能把字幕永久压进画面里，发任何平台都不会丢字幕。"),
            ("H.264 和 H.265 该怎么选？", "要发微信、老旧电视、PPT 内嵌或给不太懂电脑的人看，无脑选 H.264（兼容性 100%）；自己硬盘存资料、传 B 站/网盘省空间，选 H.265 体积能比 H.264 再小 30% 左右。"),
        ],
        "related": ["mianfei-wushuiyin-luping", "juyuwang-chuan-dawenjian", "yuancheng-fa-10g-dawenjian"],
    },
    {
        "slug": "mima-guanliqi-bitwarden",
        "en_slug": "free-1password-alternative",
        "cat_key": "privacy",
        "category": "隐私安全",
        "tool_name": "Bitwarden",
        "tool_url": "https://bitwarden.com/",
        "paid_name": "1Password / LastPass / 浏览器明文保存",
        "badge": "免费开源密码管理器 · 无限设备同步 · 零知识加密",
        "title": "2026 免费开源密码管理器 Bitwarden 实测：告别密码撞库与 1Password 高额年费",
        "h1": "一个密码用到天荒地老太危险！免费开源密码管理器 Bitwarden 防踩坑指南",
        "subtitle": "代码开源且通过第三方独立安全审计，免费版就支持 Windows、Mac、iPhone、安卓与全浏览器无限设备加密同步，彻底告别记不住密码的烦恼。",
        "meta_desc": "所有网站都用同一个密码怕撞库、1Password 订阅太贵、LastPass 限制免费设备？实测全球口碑第一的免费开源密码管理器 Bitwarden，附主密码防丢与自动填充配置教程。",
        "keywords": "免费开源密码管理器Bitwarden,密码管理软件推荐免费,Bitwarden使用教程,1Password免费平替,浏览器密码安全吗",
        "card_title": "免费开源密码管理器 Bitwarden",
        "card_sub": "Bitwarden：开源零知识端到端加密，免费版无限设备全平台自动填充",
        "verdict": "把所有账号密码存在浏览器里既不防本机木马又跨平台割裂，而 Bitwarden 免费版直接给出「无限条目 + 无限设备云同步 + 随机强密码生成」，你这辈子只需要死记好唯一一条高强度主密码。",
        "compare_headers": ["对比项目", "Bitwarden 免费版（推荐）", "1Password", "LastPass 免费版"],
        "compare_rows": [
            ["费用与设备限制", "个人永久免费、无限设备同步、无限条目", "无免费版（约 $35.88/年）", "免费版强制限制只能电脑或手机二选一"],
            ["开源与安全审计", "100% 开源、每年公开第三方安全审计报告", "闭源但安全口碑良好", "闭源，历史上曾发生严重库泄露事件"],
            ["加密机制", "本地 AES-256 零知识加密，官方看不到密码", "零知识加密", "部分元数据历史未加密"],
            ["跨平台自动填充", "Chrome/Edge/Firefox + iOS/Android 原生填充", "全平台支持", "免费版跨端受限"],
            ["私有化自建", "支持开源 Vaultwarden 极轻自托管", "不支持", "不支持"],
        ],
        "steps": [
            ("注册账号并设一条「好记但机器猜不到」的主密码", "前往 bitwarden.com 注册账号。主密码推荐采用 4 个不相关中文拼音/英文单词加数字和符号组合（例如 `QingDao-2026!Coffee#Tree`），长度 16 位以上，且绝不能和任何其他网站密码相同。"),
            ("立刻做双重保险：开启两步验证并手写备份应急纸条", "在网页后台开启 2FA 两步验证（支持微软/谷歌验证器），同时把主密码和恢复代码亲手抄在纸条上锁进家里抽屉——因为零知识加密下连官方也无法帮你找回忘掉的主密码！"),
            ("装上浏览器插件与手机 App，一键迁移旧密码", "在 Edge/Chrome 装 Bitwarden 扩展、手机装官方 App 并开启系统自动填充；然后把浏览器里以前存的明文密码导出 CSV 导入 Bitwarden，导入成功后顺手把浏览器里的明文密码和 CSV 文件彻底删掉。"),
            ("新注册网站一律用内置生成器生成 18 位随机乱码", "以后每注册一个新网站或改旧密码，直接点插件里的「密码生成器」生成独一无二的 18 位随机密码并保存，就算某家小网站数据库泄露，你的核心邮箱和支付账号也 100% 安全。"),
        ],
        "tips": [
            "强烈建议定期（比如每季度）在 Bitwarden 里执行一次「导出密码库 -> 选加密 JSON 格式」存到自己的加密 U 盘，哪怕断网或极端情况也有完整备份。",
            "浏览器插件开启自动填充时，把「自动填充仅匹配当前域名」保持默认开启，可以有效防止你在高仿钓鱼网站上不小心填入真实密码！",
            "如果你拥有自己的 NAS 或轻量服务器，还可以用开源社区的 Vaultwarden 镜像自建私有服务端，免费解锁内置 TOTP 验证码等全部高级特性。",
        ],
        "faqs": [
            ("如果我忘记了 Bitwarden 主密码怎么办？", "由于 Bitwarden 采用严格的零知识端到端加密，官方服务器不存你的主密码，忘掉就无法找回，只能删库重来。所以务必在启用第一天就手写抄一份主密码藏在家里安全处。"),
            ("Bitwarden 的服务器在国外，国内同步稳定吗？", "实测日常国内网络直连 bitwarden.com 同步和登录都很稳定，且手机/电脑本地都会保留一份加密离线缓存，断网时照样能正常查看和复制已存密码。"),
            ("Bitwarden 免费版够用吗？付费版（$10/年）多了什么？", "95% 的个人用户用免费版完全够用。$10/年 的付费版主要是多了内置 2FA 验证码生成、1GB 加密文件附件和 YubiKey 硬件密钥登录，价格也远低于同类软件。"),
            ("把密码交给密码管理器真的比自己脑子记安全吗？", "安全得多。人脑记忆必然导致「多站共用同一套密码」或用生日/手机号，黑客只要攻破一个小论坛就能撞库扫光你的全部账号；密码管理器让你每个网站都是独立 20 位随机乱码，安全性提升几个量级。"),
        ],
        "related": ["mianfei-yuancheng-zhuomian-rustdesk", "bendi-shuanglian-biji-obsidian", "mianfei-wuguanggao-jieya"],
    },
]

ZH_BY_SLUG = {p["slug"]: p for p in ZH_PAGES}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_zh_page(page: dict[str, Any]) -> str:
    canonical = f"{BASE_URL}/zh/{page['slug']}.html"
    en_href = f"../{page['en_slug']}.html"
    en_canonical = f"{BASE_URL}/{page['en_slug']}.html"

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
            {"@type": "ListItem", "position": 1, "name": "2026 免费无广告神器中文专栏", "item": f"{BASE_URL}/zh/"},
            {"@type": "ListItem", "position": 2, "name": page["card_title"], "item": canonical},
        ],
    }

    th_html = "".join(f"<th>{esc(h)}</th>" for h in page["compare_headers"])
    tr_html = []
    for row in page["compare_rows"]:
        tds = []
        for idx, cell in enumerate(row):
            cls = ' class="dim-col"' if idx == 0 else (' class="win-col"' if idx == 1 else "")
            tds.append(f"<td{cls}>{esc(cell)}</td>")
        tr_html.append(f"<tr>{''.join(tds)}</tr>")

    steps_html = []
    for i, (st_title, st_body) in enumerate(page["steps"], start=1):
        steps_html.append(
            f'<div class="step-card">'
            f'<div class="step-num">STEP 0{i}</div>'
            f'<h3>{esc(st_title)}</h3>'
            f'<p>{esc(st_body)}</p>'
            f'</div>'
        )

    tips_html = "\n      ".join(f"<li>{esc(t)}</li>" for t in page["tips"])

    faqs_html = []
    for i, (q, a) in enumerate(page["faqs"]):
        open_attr = " open" if i == 0 else ""
        faqs_html.append(
            f'<details class="faq-item"{open_attr}>'
            f'<summary>{esc(q)}</summary>'
            f'<p>{esc(a)}</p>'
            f'</details>'
        )

    related_html = []
    for rel_slug in page["related"]:
        rel = ZH_BY_SLUG[rel_slug]
        related_html.append(
            f'<a class="rel-card" href="./{rel["slug"]}.html">'
            f'<span class="rel-cat">{esc(rel["category"])}</span>'
            f'<strong>{esc(rel["card_title"])}</strong>'
            f'<span>{esc(rel["card_sub"])}</span>'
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
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{canonical}">
<link rel="alternate" hreflang="en" href="{en_canonical}">
<link rel="alternate" hreflang="x-default" href="{en_canonical}">
<meta property="og:type" content="article">
<meta property="og:locale" content="zh_CN">
<meta property="og:site_name" content="2026 免费无广告软件神器中文专栏">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["meta_desc"])}">
<meta property="og:url" content="{canonical}">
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
.nav-links {{ display: flex; gap: 14px; flex-wrap: wrap; align-items: center; font-size: 13px; }}
.nav-links a {{ color: var(--dim); }}
.nav-links a:hover {{ color: var(--mint); text-decoration: none; }}
.lang-pill {{
  background: rgba(96,165,250,.15);
  border: 1px solid rgba(96,165,250,.4);
  color: var(--blue) !important;
  padding: 3px 10px;
  border-radius: 999px;
  font-weight: 600;
}}
.lang-pill:hover {{ background: rgba(96,165,250,.26); }}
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
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 12px;
}}
.cta-item {{
  background: rgba(19,27,44,.92);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 14px;
}}
.cta-item h3 {{ margin: 0 0 6px; font-size: 15px; }}
.cta-item p {{ margin: 0 0 10px; font-size: 13px; color: var(--dim); }}
.cta-tag {{
  display: inline-block;
  font-size: 12px;
  color: var(--amber);
  font-weight: 600;
}}
footer {{ margin-top: 28px; text-align: center; font-size: 13px; color: var(--dim); }}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="./">← 中文神器首页 · <span>2026 免费无广告工具清单</span></a>
    <nav class="nav-links" aria-label="页内导航">
      <a href="#compare">核心对比表</a>
      <a href="#steps">防踩坑实操</a>
      <a href="#tips">进阶技巧</a>
      <a href="#faq">常见问答</a>
      <a class="lang-pill" href="{en_href}">EN / 国际版 ⇄</a>
    </nav>
  </div>
</header>

<div class="wrap">
  <div class="crumb"><a href="./">中文首页</a> / {esc(page["category"])} / {esc(page["card_title"])}</div>

  <section class="hero">
    <span class="badge">{esc(page["badge"])}</span>
    <h1>{esc(page["h1"])}</h1>
    <p class="sub">{esc(page["subtitle"])}</p>
    <div class="hero-actions">
      <a class="btn-primary" href="{esc(page["tool_url"])}" target="_blank" rel="noopener">直达 {esc(page["tool_name"])} 官网 &rarr;</a>
      <a class="btn-ghost" href="./">查看全部 12 篇中文避坑对比</a>
    </div>
  </section>

  <div class="verdict">
    <div class="verdict-label">⚡ 一句话实测结论</div>
    <p>{esc(page["verdict"])}</p>
  </div>

  <section id="compare" class="block">
    <h2>📊 {esc(page["tool_name"])} vs {esc(page["paid_name"])} 深度对比</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>{th_html}</tr></thead>
        <tbody>{''.join(tr_html)}</tbody>
      </table>
    </div>
  </section>

  <section id="steps" class="block">
    <h2>🛠️ 4 步防踩坑实操指南</h2>
    <div class="steps-grid">
      {''.join(steps_html)}
    </div>
  </section>

  <section id="tips" class="block">
    <h2>💡 实测避坑与进阶提效要点</h2>
    <ul class="tips-list">
      {tips_html}
    </ul>
  </section>

  <section id="faq" class="block">
    <h2>❓ 高频常见问题解答（FAQ）</h2>
    {''.join(faqs_html)}
  </section>

  <section class="block">
    <h2>🔗 更多中文高搜免费神器对比</h2>
    <div class="rel-grid">
      {''.join(related_html)}
    </div>
  </section>

  <section class="cta-box">
    <h2>🚀 持续更新免费无广告神器实测与避坑视频</h2>
    <p>如果这篇对比帮您避开了会员订阅或流氓广告坑，欢迎关注我们的全平台实测频道，第一时间获取最新免费提效工具与视频演示：</p>
    <div class="cta-grid">
      <div class="cta-item">
        <h3>🎬 快手号「网天下AIGC」</h3>
        <p>60 秒真实录屏演示免费神器安装防踩坑与实操提效技巧。</p>
        <span class="cta-tag">快手 App 搜索关注：网天下AIGC</span>
      </div>
      <div class="cta-item">
        <h3>📺 B站主页（实测长视频）</h3>
        <p>完整参数配置、开源平替横评与离线效率工具实测演示。</p>
        <a href="{BILIBILI_URL}" target="_blank" rel="noopener">前往 B站主页 &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>📝 知乎专栏（深度避坑长文）</h3>
        <p>硬核工具横评、本地离线工作流与效率提速实操笔记。</p>
        <a href="{ZHIHU_URL}" target="_blank" rel="noopener">阅读知乎专栏 &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>▶️ 油管频道（YouTube）</h3>
        <p>海外同步更新中英双语开源软件实测与极速上手短视频。</p>
        <a href="{YOUTUBE_URL}" target="_blank" rel="noopener">订阅油管频道 &rarr;</a>
      </div>
    </div>
  </section>

  <footer>
    <a href="./">中文首页</a> · <a href="../">English / 国际版</a> · 开源托管于 <a href="https://github.com/Aa8601213213/free-no-ads-tools-2026" target="_blank" rel="noopener">GitHub</a> · <a href="../sitemap.xml">Sitemap</a> · 更新于 {LASTMOD}
  </footer>
</div>
</body>
</html>
"""


def render_zh_index() -> str:
    canonical = f"{BASE_URL}/zh/"
    item_list_ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "2026 中文免费无广告软件神器大全（12 篇高搜痛点对比专栏）",
        "url": canonical,
        "numberOfItems": len(ZH_PAGES),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx,
                "name": p["card_title"],
                "url": f"{BASE_URL}/zh/{p['slug']}.html",
            }
            for idx, p in enumerate(ZH_PAGES, start=1)
        ],
    }

    cards_data = [
        {
            "slug": p["slug"],
            "cat": p["cat_key"],
            "category": p["category"],
            "title": p["card_title"],
            "tool": p["tool_name"],
            "paid": p["paid_name"],
            "sub": p["card_sub"],
            "url": p["tool_url"],
        }
        for p in ZH_PAGES
    ]

    static_cards = []
    for p in ZH_PAGES:
        static_cards.append(
            f'      <article class="card" data-cat="{p["cat_key"]}" data-search="{esc((p["card_title"] + " " + p["tool_name"] + " " + p["paid_name"] + " " + p["card_sub"] + " " + p["keywords"]).lower())}">\n'
            f'        <div>\n'
            f'          <div class="card-top"><span class="pill">{esc(p["category"])}</span><span class="guide-arrow">实测对比 &rarr;</span></div>\n'
            f'          <h2><a href="./{p["slug"]}.html">{esc(p["card_title"])}</a></h2>\n'
            f'          <p class="desc">{esc(p["card_sub"])}</p>\n'
            f'          <div class="meta">推荐神器：<b>{esc(p["tool_name"])}</b> · 平替：{esc(p["paid_name"])}</div>\n'
            f'        </div>\n'
            f'        <div class="card-actions">\n'
            f'          <a class="btn" href="./{p["slug"]}.html">看对比与防坑教程 &rarr;</a>\n'
            f'          <a class="btn-sub" href="{esc(p["tool_url"])}" target="_blank" rel="noopener">官网 ↗</a>\n'
            f'        </div>\n'
            f'      </article>'
        )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>2026 中文免费无广告软件神器大全：12 篇高搜痛点对比与防踩坑教程</title>
<meta name="description" content="专为国内电脑用户整理的 12 篇免费无广告神器实测对比：免费PDF去水印合并、C盘清理、局域网不限速传大文件、远程发10G大文件、无水印录屏、无广告解压、RustDesk远程桌面、LibreOffice、Obsidian、Everything、HandBrake、Bitwarden。">
<meta name="keywords" content="免费无广告软件大全,免费PDF去水印合并,C盘清理神器,局域网传大文件,远程发10G大文件,免费无水印录屏,免费无广告解压缩,RustDesk远程桌面,LibreOffice,Obsidian,Everything,HandBrake,Bitwarden">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{canonical}">
<link rel="alternate" hreflang="en" href="{BASE_URL}/">
<link rel="alternate" hreflang="x-default" href="{BASE_URL}/">
<meta property="og:type" content="website">
<meta property="og:locale" content="zh_CN">
<meta property="og:title" content="2026 中文免费无广告软件神器大全：12 篇高搜痛点对比与防踩坑教程">
<meta property="og:description" content="告别流氓弹窗与会员套路！12 篇中文实测对比表 + 4 步防踩坑操作，覆盖办公、清理、传文件、录屏、远程与隐私安全。">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(item_list_ld, ensure_ascii=False, indent=2)}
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
.topbar {{
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(11,16,27,.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}}
.topbar-inner {{
  max-width: 1080px;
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
.lang-switch {{ display: flex; gap: 8px; align-items: center; font-size: 13px; }}
.lang-btn {{
  padding: 4px 12px;
  border-radius: 999px;
  border: 1px solid var(--line);
  color: var(--dim);
  background: var(--surface);
  font-weight: 600;
}}
.lang-btn.active {{
  background: rgba(52,211,153,.18);
  border-color: rgba(52,211,153,.5);
  color: var(--mint);
}}
.lang-btn:hover {{ border-color: var(--blue); color: var(--blue); text-decoration: none; }}
.wrap {{ max-width: 1080px; margin: 0 auto; padding: 26px 20px 72px; }}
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
  padding: 3px 10px;
  border-radius: 999px;
  margin-bottom: 12px;
}}
h1 {{ margin: 0 0 10px; font-size: 26px; line-height: 1.32; }}
.sub {{ margin: 0; color: var(--dim); font-size: 14.5px; }}
.controls {{
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  align-items: center;
  margin-bottom: 18px;
}}
.search {{
  flex: 1 1 260px;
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
.card-top {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; margin-bottom: 8px; }}
.card h2 {{ margin: 0 0 6px; font-size: 17.5px; }}
.card h2 a {{ color: var(--txt); }}
.card h2 a:hover {{ color: var(--mint); text-decoration: none; }}
.pill {{
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--surface2);
  color: var(--blue);
  border: 1px solid var(--line);
}}
.guide-arrow {{ font-size: 12px; color: var(--mint); font-weight: 600; }}
.desc {{ color: var(--dim); font-size: 13.5px; margin: 0 0 10px; }}
.meta {{ font-size: 12px; color: var(--dim); margin-bottom: 14px; }}
.meta b {{ color: var(--amber); font-weight: 600; }}
.card-actions {{ display: flex; gap: 8px; }}
.btn {{
  flex: 2;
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
.cta-box {{
  margin-top: 30px;
  background: linear-gradient(135deg, rgba(96,165,250,.10), rgba(52,211,153,.10));
  border: 1px solid rgba(52,211,153,.35);
  border-radius: 16px;
  padding: 22px;
}}
.cta-box h2 {{ margin: 0 0 8px; font-size: 19px; }}
.cta-box > p {{ margin: 0 0 16px; color: var(--dim); font-size: 14px; }}
.cta-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; }}
.cta-item {{
  background: rgba(19,27,44,.92);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 14px;
}}
.cta-item h3 {{ margin: 0 0 6px; font-size: 15px; }}
.cta-item p {{ margin: 0 0 10px; font-size: 13px; color: var(--dim); }}
.cta-tag {{ display: inline-block; font-size: 12px; color: var(--amber); font-weight: 600; }}
footer {{ margin-top: 28px; text-align: center; font-size: 13px; color: var(--dim); }}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="./">🧰 <span>2026 中文免费无广告软件神器大全</span></a>
    <nav class="lang-switch" aria-label="语言切换">
      <a class="lang-btn active" href="./">中文专栏 (12篇)</a>
      <a class="lang-btn" href="../">English / 国际版 ⇄</a>
      <a class="lang-btn" href="{OFFLINE_TOOLS_URL}" target="_blank" rel="noopener">免费离线工具台 ↗</a>
    </nav>
  </div>
</header>

<div class="wrap">
  <section class="hero">
    <span class="badge">2026 中文高搜痛点专版 · 0 广告 · 永久免费 / 开源 · 含对比表与 4 步防踩坑教程</span>
    <h1>告别会员套路与流氓弹窗：12 个永久免费纯净神器中文实测专栏</h1>
    <p class="sub">精选国内最高频办公与装机痛点：PDF 去水印合并、C 盘秒清、局域网与 10G 远程传大文件、无水印录屏、无广告解压、RustDesk 远程桌面、LibreOffice、Obsidian、Everything、HandBrake、Bitwarden。</p>
  </section>

  <div class="controls">
    <input id="q" class="search" type="search" placeholder="输入痛点关键词（如 PDF / C盘 / 传大文件 / 录屏 / 解压 / 远程 / 笔记 / 密码）...">
    <button class="tab active" data-cat="all">全部 (12)</button>
    <button class="tab" data-cat="office">办公与笔记 (3)</button>
    <button class="tab" data-cat="windows">清理与装机 (3)</button>
    <button class="tab" data-cat="transfer">传大文件 (2)</button>
    <button class="tab" data-cat="media">录屏与视频 (2)</button>
    <button class="tab" data-cat="remote">远程控制 (1)</button>
    <button class="tab" data-cat="privacy">密码安全 (1)</button>
  </div>

  <main id="grid" class="grid">
{chr(10).join(static_cards)}
  </main>

  <section class="cta-box">
    <h2>🚀 关注全平台实测频道，不错过更多免费无广告效率神器</h2>
    <p>持续分享真实录屏演示、开源软件防踩坑配置与纯本地离线工具，欢迎一键关注：</p>
    <div class="cta-grid">
      <div class="cta-item">
        <h3>🎬 快手号「网天下AIGC」</h3>
        <p>60 秒直观录屏，带你避开收费套壳站与流氓捆绑软件。</p>
        <span class="cta-tag">快手 App 搜索关注：网天下AIGC</span>
      </div>
      <div class="cta-item">
        <h3>📺 B站主页（实测长视频）</h3>
        <p>完整参数配置、软件横评与电脑提速保姆级教程。</p>
        <a href="{BILIBILI_URL}" target="_blank" rel="noopener">前往 B站主页 &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>📝 知乎专栏（深度图文）</h3>
        <p>硬核工具横评、本地离线方案与避坑复盘长文。</p>
        <a href="{ZHIHU_URL}" target="_blank" rel="noopener">阅读知乎专栏 &rarr;</a>
      </div>
      <div class="cta-item">
        <h3>▶️ 油管频道（YouTube）</h3>
        <p>中英双语开源软件实测短视频与工具推荐同步更新。</p>
        <a href="{YOUTUBE_URL}" target="_blank" rel="noopener">订阅油管频道 &rarr;</a>
      </div>
    </div>
  </section>

  <footer>
    <a href="../">切换至 English / 国际版首页</a> · 开源托管于 <a href="https://github.com/Aa8601213213/free-no-ads-tools-2026" target="_blank" rel="noopener">GitHub (Aa8601213213/free-no-ads-tools-2026)</a> · <a href="../sitemap.xml">Sitemap (26 URLs)</a> · 更新于 {LASTMOD}
  </footer>
</div>

<script>
const qInput = document.getElementById('q');
const cards = Array.from(document.querySelectorAll('#grid .card'));
let curCat = 'all';

function applyFilter() {{
  const kw = qInput.value.trim().toLowerCase();
  cards.forEach(card => {{
    const catOk = curCat === 'all' || card.dataset.cat === curCat;
    const kwOk = !kw || card.dataset.search.includes(kw);
    card.style.display = (catOk && kwOk) ? '' : 'none';
  }});
}}

document.querySelectorAll('.tab').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    curCat = btn.dataset.cat;
    applyFilter();
  }});
}});
qInput.addEventListener('input', applyFilter);
</script>
</body>
</html>
"""


def update_root_index(root: Path) -> None:
    index_path = root / "index.html"
    content = index_path.read_text(encoding="utf-8")

    # Add hreflang alternates if not present
    if 'hreflang="zh-CN"' not in content:
        hreflang_block = (
            f'<link rel="canonical" href="{BASE_URL}/">\n'
            f'<link rel="alternate" hreflang="en" href="{BASE_URL}/">\n'
            f'<link rel="alternate" hreflang="zh-CN" href="{BASE_URL}/zh/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}/">'
        )
        content = content.replace(f'<link rel="canonical" href="{BASE_URL}/">', hreflang_block, 1)

    # Add topbar CSS if not present
    if ".lang-topbar" not in content:
        topbar_css = """.lang-topbar {
  position: sticky;
  top: 0;
  z-index: 20;
  background: rgba(11,16,27,.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
}
.lang-topbar-inner {
  max-width: 1080px;
  margin: 0 auto;
  padding: 10px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}
.lang-brand { font-weight: 700; color: var(--txt); font-size: 14px; }
.lang-brand span { color: var(--mint); }
.lang-switch { display: flex; gap: 8px; align-items: center; font-size: 13px; }
.lang-btn {
  padding: 4px 12px;
  border-radius: 999px;
  border: 1px solid var(--line);
  color: var(--dim);
  background: var(--surface);
  font-weight: 600;
}
.lang-btn.active {
  background: rgba(52,211,153,.18);
  border-color: rgba(52,211,153,.5);
  color: var(--mint);
}
.lang-btn:hover { border-color: var(--blue); color: var(--blue); text-decoration: none; }
footer {"""
        content = content.replace("footer {", topbar_css, 1)

    # Add topbar HTML right after <body> if not present
    if 'class="lang-topbar"' not in content:
        topbar_html = """<body>
<header class="lang-topbar">
  <div class="lang-topbar-inner">
    <a class="lang-brand" href="./">🧰 <span>Free No-Ads Tools 2026</span></a>
    <nav class="lang-switch" aria-label="Language Switcher">
      <a class="lang-btn active" href="./">Global / EN (12)</a>
      <a class="lang-btn" href="./zh/">🇨🇳 中文高搜专栏 (12篇) ⇄</a>
      <a class="lang-btn" href="https://space.bilibili.com/105344475" target="_blank" rel="noopener">B站实测 ↗</a>
    </nav>
  </div>
</header>"""
        content = content.replace("<body>", topbar_html, 1)

    index_path.write_text(content, encoding="utf-8", newline="\n")


def render_sitemap_26() -> tuple[str, list[str]]:
    url_list: list[str] = [f"{BASE_URL}/"]
    for slug in EN_SLUGS:
        url_list.append(f"{BASE_URL}/{slug}.html")
    url_list.append(f"{BASE_URL}/zh/")
    for p in ZH_PAGES:
        url_list.append(f"{BASE_URL}/zh/{p['slug']}.html")

    entries = []
    for u in url_list:
        is_index = u.endswith("/")
        freq = "weekly" if is_index else "monthly"
        prio = "1.0" if u == f"{BASE_URL}/" else ("0.95" if u == f"{BASE_URL}/zh/" else "0.85")
        entries.append(
            f"""  <url>
    <loc>{u}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        )

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    return xml, url_list


def main() -> None:
    root = Path(__file__).resolve().parent
    zh_dir = root / "zh"
    zh_dir.mkdir(parents=True, exist_ok=True)

    for p in ZH_PAGES:
        out = zh_dir / f"{p['slug']}.html"
        out.write_text(render_zh_page(p), encoding="utf-8", newline="\n")

    (zh_dir / "index.html").write_text(render_zh_index(), encoding="utf-8", newline="\n")
    update_root_index(root)

    sitemap_xml, url_list = render_sitemap_26()
    (root / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8", newline="\n")

    key_file = root / f"{INDEXNOW_KEY}.txt"
    key_file.write_text(INDEXNOW_KEY, encoding="utf-8", newline="\n")

    print(f"Generated {len(ZH_PAGES)} CN SEO pages + zh/index.html + updated index.html")
    print(f"Updated sitemap.xml with {len(url_list)} total URLs")
    print(f"Created IndexNow key file: {key_file.name}")


if __name__ == "__main__":
    main()
