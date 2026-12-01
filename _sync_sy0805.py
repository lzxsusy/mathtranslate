# -*- coding: utf-8 -*-
"""把 SY08-05（Gaitsgory《归纳凝聚层》）从开发仓同步进 gitee_shuyi 发布仓。

对照 _sync_sy0270.py 的既有做法；差异：
  * 工程文件/pages（124 张页图，28 MB）与底本 PDF 不随仓；
  * 成品不随仓（arXiv 预印本底本 → L3 外链），故开发仓 成品/ 整个跳过；
  * 保留 源码/wrappers/（单节编译脚手架）与 工程文件/work 下的脚本与 tsv。
"""
import io
import os
import shutil

DEV = r"C:\Users\admin\Desktop\数译发布\shuyi\translations\SY08-05_归纳凝聚层"
PUB = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi"
PID = "SY08-05"
NAME = "SY08-05_归纳凝聚层"

SRC_SKIP = ("*.aux", "*.log", "*.out", "*.toc", "*.fls", "*.pdf", "*.png",
            "*.synctex.gz", "chk_*", "tmp_*", "main.png")
WORK_SKIP = ("pages", "pv", "crop", "crops", "t", "__pycache__", "*.pyc",
             "*.png", "check_report.tsv")


def copy_src(dst):
    shutil.copytree(os.path.join(DEV, "源码"), dst,
                    ignore=shutil.ignore_patterns(*SRC_SKIP))


def copy_eng(dst):
    o = os.path.join(DEV, "工程文件")
    os.makedirs(dst, exist_ok=True)
    for f in os.listdir(o):
        p = os.path.join(o, f)
        if f == "pages":
            continue
        if os.path.isdir(p):
            shutil.copytree(p, os.path.join(dst, f),
                            ignore=shutil.ignore_patterns(*WORK_SKIP),
                            dirs_exist_ok=True)
        elif f.endswith(".py") or f.endswith(".md") or f.endswith(".ps1"):
            shutil.copy2(p, os.path.join(dst, f))


def main():
    meta = os.path.join(PUB, "03_translations_meta", PID)
    os.makedirs(meta, exist_ok=True)
    shutil.copy2(os.path.join(DEV, "投稿信息.md"), os.path.join(meta, "投稿信息.md"))

    dst = os.path.join(PUB, "08_source_code", NAME)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)

    copy_src(os.path.join(dst, "源码"))
    copy_eng(os.path.join(dst, "工程文件"))
    shutil.copytree(os.path.join(DEV, "资料卡"), os.path.join(dst, "资料卡"))
    shutil.copy2(os.path.join(DEV, "投稿信息.md"), os.path.join(dst, "投稿信息.md"))

    reg = os.path.join(PUB, "RELEASE_REGISTER.csv")
    raw = io.open(reg, encoding="utf-8-sig").read()
    if PID not in raw:
        row = (PID + ",归纳凝聚层,08_source_code/" + NAME +
               ",arXiv 预印本,arXiv:1105.4857v8（D. Gaitsgory，2018-05-28 定稿；v1 2011-05），124 页,"
               "演绎作品；底本权利归原作者/出版方,低,L2 公开·受限（可撤下）,申请获取（暂无外链）,否,,"
               "L4 禁入,auto,合规,2026-12-01,"
               "底本为 arXiv 长文（124 页，未在期刊发表）；124 页全译，中译本 131 页正文（全书 141 页），"
               "190 条编号陈述、译注 35 条、勘误 25 条、术语 209 条；资料卡五件套 + 概念卡 10 张 + 导读 3 篇；"
               "编号与底本逐条对应，页码有 0～+5 偏移")
        if not raw.endswith("\n"):
            raw += "\n"
        io.open(reg, "w", encoding="utf-8-sig", newline="").write(raw + row + "\n")
        print("register: 已追加一行")
    else:
        print("register: 已存在，跳过")

    n = sum(len(f) for _, _, f in os.walk(dst))
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(dst) for f in fs)
    print("files:", n, "size:", round(size / 1048576, 2), "MB")


if __name__ == "__main__":
    main()
