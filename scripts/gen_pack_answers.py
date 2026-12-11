# -*- coding: utf-8 -*-
"""Generate printable A4 answer pages for 单元冲刺 + 完整摸底卷; update print-index.

Full-exam answers are compressed to fit on ONE A4 page.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from docx_utils import docx_to_pdf, set_run_font
from theme import BRAND_DEEP, BRAND_ORANGE_RED, BRAND_ORANGE_YELLOW, INK

ROOT = Path(__file__).resolve().parents[1]
OUT_SA = ROOT / "printables" / "sprint-answers"
OUT_FA = ROOT / "printables" / "full-answers"
INDEX = ROOT / "print-index.json"

SPRINT_ANSWERS = {
    "u1": {
        "title": "第一单元冲刺 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "繁星、模糊、浩浩荡荡、山崩地裂、鹅卵石、逐渐",
            ("h", "二、多音 / 错读"),
            "观潮 cháo；朝阳 zhāo；霎时 shà；萤火虫 yíng",
            ("h", "三、园地默写"),
            "《鹿柴》：空山不见人，但闻人语响。返景入深林，复照青苔上。",
            "《赠刘景文》：一年好景君须记，最是橙黄橘绿时。",
            ("h", "四、仿写 / 五、短阅读"),
            "忽然……过了一会儿……（通顺即可）。潮来声势相关题：意思对即可。",
        ],
    },
    "u2": {
        "title": "第二单元冲刺 · 参考答案",
        "lines": [
            ("h", "一、字词"),
            "身份、揭晓、注视、的确、证明、蝙蝠、呼风唤雨",
            ("h", "二、选字 / 多音"),
            "提纲、井冈山、纲要；即使、既然、立即；具体、俱乐部、俱备",
            "蝙蝠 biān；一溜烟 liù；避开 bì",
            ("h", "三、改写 + 园地"),
            "并列展开：……的时候……，……的时候……，……的时候也……",
            "设问：是谁……呢？当然是……。",
            "人非生而知之者，孰能无惑？博学之，审问之，慎思之，明辨之，笃行之。善疑者，不疑人之所疑，而疑人之所不疑。",
            ("h", "四、阅读"),
            "词语意思对即可；能按内容/写法/生活分类提问即可。",
        ],
    },
    "u3": {
        "title": "第三单元冲刺 · 参考答案",
        "lines": [
            ("h", "一、字词"),
            "光滑、嫩绿、爬山虎、均匀、空隙、住宅、慎重",
            ("h", "二、多音 / 错别字"),
            "投降 xiáng / 降低 jiàng；歌曲 qǔ / 曲折 qū；茎 jīng；谨慎 shèn",
            "痕迹；平坦；触角",
            ("h", "三、诗句 / 俗语"),
            "横看成岭侧成峰，远近高低各不同；缘＝因为",
            "一场秋雨一场寒，十场秋雨要穿棉",
            ("h", "四、观察 + 阅读"),
            "仿写写出变化即可；潜伏：隐藏、埋伏。",
        ],
    },
}

# Compact one-page keys for full exams
FULL_ANSWERS = {
    "u1": {
        "title": "第一单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "繁星；模糊；飞舞；柔和；梦幻",
            ("h", "二、读音有误"),
            "1.③（萤火虫 yíng）　2.②（霎时 shà）　3.无（均正确；若③印成 qiāo 则选③）",
            ("h", "三、错别字"),
            "1.蜜→密　2.近→进　3.浙→渐",
            ("h", "四、填空"),
            "第六笔：横；“外围”选②（四周；周围）",
            ("h", "五、词语补充"),
            "①细②无③云④悄⑤私⑥欲；1.①②④⑤；2.画面描写通顺即可",
            ("h", "六、片段描写"),
            "用上加点时间词、通顺即可",
            ("h", "七、古诗"),
            "宋　苏轼　（②）",
            ("h", "八、阅读"),
            "（一）1.②淡紫色、①文雅　2.画：却也能为一个可怜的蚂蚁遮阳　3.小花；善良/坚强等",
            "（二）1.③北戴河日出　2.非常广阔、没有边际　3.画面想象通顺即可　4.兴奋/赞美等",
            ("h", "九、习作"),
            "略（地点清楚、特别之处与推荐理由）",
        ],
    },
    "u2": {
        "title": "第二单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "身份；揭晓；注视；的确；证明",
            ("h", "二、加点字读音"),
            "qiú；biān；bì；yíng；liù；rāng",
            ("h", "三、选字组词"),
            "提纲、井冈山、纲要；泡沫、末尾、飞沫；即使、既然、立即；具体、俱乐部、俱备",
            ("h", "四、改写"),
            "1.那盏灯晴天的时候亮着，阴天的时候亮着，雨天的时候也亮着。",
            "2.是谁把家里打扫得干干净净呢？当然是妈妈。",
            ("h", "五、日积月累"),
            "人非生而知之者；不学不成，不问不知（以教材为准）；博学/审问/慎思/明辨/笃行；不疑人之所疑，而疑人之所不疑",
            ("h", "六、阅读"),
            "（一）笼罩：像笼子罩住/乌云遮盖；画形成过程句；分类提问即可",
            "（二）画掉：托管、嘱托、预备（留：接替、嘱咐、预先）；口若悬河；无计可施；纸上谈兵；印象言之有理即可",
            ("h", "七、习作"),
            "略（事例具体，写出人物特点）",
        ],
    },
    "u3": {
        "title": "第三单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "光滑；嫩绿；爬山虎；均匀；空隙",
            ("h", "二、加点字读音"),
            "1.投降 xiáng；降低 jiàng　2.歌曲 qǔ；曲折 qū　3.茎 jīng；谨慎 shèn",
            ("h", "三、选择"),
            "1.（1）③痕际→痕迹　（2）②平担→平坦　（3）②触脚→触角　2.②（缘＝因为；①可怜≠可惜；③逊≠谦逊）",
            ("h", "四、填空"),
            "1.一场秋雨一场寒，十场秋雨穿上棉　2.横看成岭侧成峰，远近高低各不同",
            "3.示例：更喜欢小明（观察细腻/有比喻/写出变化）",
            ("h", "五、阅读（一）米虫"),
            "1.潜伏：隐藏、埋伏；文中指米虫藏在米里。",
            "2.表：倾斜后—转圈走/像走台步，发现可写「样子像模特、很美」；侧翻—发现可写「生存能力强/很聪明」",
            "3.开放题：写清观察对象与发现即可",
            ("h", "五、阅读（二）它们的聪明与愚笨"),
            "1.（1）×（居民们＝黄蜂）　（2）×（直接倒会被土壤吸收到不了蜂巢，不是「立刻激怒」）　（3）√",
            "2.画：决定等到夜幕降临时再回来。到那时，巢穴里的居民们都会从田野回到家中。",
            "3.示例：边捉黄蜂边聊天、提问学习，虽有风险却很愉快（意思对即可）",
            ("h", "六、习作"),
            "略（日记形式，题目自拟，写出观察收获与真实感受）",
        ],
    },
    "u4": {
        "title": "第四单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "宇宙；精疲力竭；敬佩",
            ("h", "二、选择"),
            "1.②（茉莉 mò、违抗 wéi；③「下降」xiáng 错，应为 jiàng）",
            "2.①（瑰、溺均为 13 画）",
            "3.②竖",
            "4.（1）④醒目　（2）①清醒　（3）③大梦初醒　（4）③提醒",
            "5.④（神话并非字面「真实」）",
            ("h", "三、填空"),
            "1.立即；既然；即时；即刻",
            "2.游于东海；常衔西山之木石",
            ("h", "四、连线"),
            "三头六臂—哪吒；未卜先知—诸葛亮；各显神通—八仙；开天辟地—盘古",
            ("h", "五、（一）共工怒撞不周山"),
            "1.（1）生灵涂炭　（2）走投无路",
            "2.指挥；不甘；震撼（在文中括号正确项下画√）",
            "3.起因：共工与祝融争统治权大战；结果：不周山断，天倾西北、地陷东南",
            "4.开放题（意思对即可）",
            ("h", "五、（二）常羲沐月"),
            "1.温柔；敬佩　2.想象通顺即可",
            "3.卡片：常羲沐月／常羲／银河沐月等／感受言之有理　4.开放题",
        ],
    },
    "u5": {
        "title": "第五单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "全身；无可奈何；力量；牺牲；勇气",
            ("h", "二、读音"),
            "1.xiù；nài　2.liàn",
            ("h", "三、选择"),
            "1.③鼓　2.①（躯第九笔为区部起笔后的竖折类笔画，选乚）　3.①纪　记",
            ("h", "四、选词"),
            "1.奋力　2.强大",
            ("h", "五、（一）春分，一个好玩的节气"),
            "1.（3）做成煎蛋　（1）上网查找　（2）买蛋挑战成功（起因①经过②结果③）",
            "2.做法：立在大理石上反复尝试等；心情：着急／失望／不甘等（意思对即可）",
            "3.示例：春分有竖蛋习俗，自己动手体验很有趣（意思对即可）",
            ("h", "五、（二）巧手奶奶"),
            "1.（1）√　（2）×　（3）√　（4）×",
            "2.画：手指像两只蝴蝶一样上下翻飞……（第④段动作句）",
            "3.结合技艺高超、热情教人、虚心学习等谈理解（意思对即可）",
            ("h", "六、习作"),
            "略（题目自拟；写清起因、经过、结果）",
        ],
    },
    "u6": {
        "title": "第六单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "智慧；修筑；金碧辉煌",
            ("h", "二、错别字"),
            "1.冒→茂　2.末→沫　3.园→围",
            ("h", "三、照样子写"),
            "开放题（用具体数字介绍一处景物／工程）",
            ("h", "四、修改符号"),
            "因庆→国庆；语序：战国时期李冰；水力→水利；都江理→都江堰；标点酌改",
            ("h", "五、默写"),
            "故人西辞黄鹤楼，烟花三月下扬州。孤帆远影碧空尽，唯见长江天际流。",
            ("h", "六、（一）良渚"),
            "1.城址区→瑶山祭坛与贵族墓地→老虎岭遗址→返回",
            "2.画：高速公路和国道改道…等",
            "3.开放题（珍惜遗产、传承文化等）",
            ("h", "六、（二）鼓浪屿"),
            "1.（1）√　（2）×",
            "2.画关键句（多元文化／全球公民精神等）",
            "3.另外一种风格／独特等",
            "4.开放题（限流、社区参与等）",
            ("h", "七、习作"),
            "略（写清一处中国世界文化遗产）",
        ],
    },
    "u7": {
        "title": "第七单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "垂头丧气；胳膊；无缘无故；通情达理",
            ("h", "二、选择"),
            "1.①　2.②　3.①　4.②（辣的部首是辛，不是束）",
            ("h", "三、选词填空"),
            "1.②挑大梁　2.③占上风　3.⑥破天荒",
            ("h", "四、填空"),
            "1.多子折枝；诸儿竞走；唯戎",
            "2.机不可失，时不再来",
            "3.尺有所短，寸有所长",
            ("h", "五、（一）不要生气"),
            "1.示例：翻跟头／打雪仗等（动宾式）",
            "2.香喷喷的花园；绿油油的菜田",
            "3.阳光、蝴蝶、蒲公英的种子、柳絮",
            "4.②",
            ("h", "五、（二）槐树的孩子"),
            "1.开放题（画句+批注，言之成理即可）",
            "2.信以为真：把假的／玩笑话当真",
            "3.（1）③　（2）②",
            "4.吃槐花长大、在树下读书玩耍，与槐树相伴成长（意思对即可）",
            ("h", "六、习作"),
            "略（补全心情词；写清经过与感受）",
        ],
    },
    "u8": {
        "title": "第八单元完整摸底卷 · 参考答案",
        "lines": [
            ("h", "一、看拼音写词语"),
            "葡萄；将士；建设；默默；奉献；崛起",
            ("h", "二、选择"),
            "1.③　2.②（斥的部首是斤，不是厂）　3.④　4.①",
            ("h", "三、填空"),
            "不教胡马度阴山；古来征战几人回",
            ("h", "四、（一）小米的回忆"),
            "1.满不在乎：一点儿也不放在心上／不在意",
            "2.生命力（生长特点）；味道（食用）；营养",
            "3.（1）×　（2）√　（3）×",
            ("h", "四、（二）气节高尚的朱自清"),
            "1.发放“面粉配给证”；维护中国人的尊严和气节；在宣言上签字；叮嘱家人不要要配给的美援面粉",
            "2.画：“中国自古以来就有‘不受嗟来之食’的美德……”句",
            "3.开放题（有骨气／爱国／气节高尚等，结合拒美援面粉与临终叮嘱）",
            ("h", "五、习作"),
            "略（书信格式；写清心里话）",
        ],
    },
}


def tight_doc(*, margin=1.4):
    from docx import Document
    from docx.oxml.ns import qn

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(margin)
    sec.right_margin = Cm(margin)
    sec.top_margin = Cm(1.1)
    sec.bottom_margin = Cm(1.1)
    st = doc.styles["Normal"]
    st.font.name = "宋体"
    st.font.size = Pt(10)
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    return doc


def add_p(doc, text, *, size=10, bold=False, color=None, center=False, after=2, before=0, font="宋体"):
    para = doc.add_paragraph()
    if center:
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(before)
    para.paragraph_format.space_after = Pt(after)
    para.paragraph_format.line_spacing = 1.05
    run = para.add_run(text)
    set_run_font(run, name_cn=font, size=size, bold=bold, color=color or INK)
    return para


def save_pair(doc, folder: Path, stem: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    docx = folder / f"{stem}.docx"
    pdf = folder / f"{stem}.pdf"
    doc.save(str(docx))
    try:
        docx_to_pdf(docx, pdf)
    except Exception as e:
        print("COM pdf fail", e)
        import subprocess

        ps = (
            f"$w=New-Object -ComObject Word.Application; $w.Visible=$false; "
            f"$d=$w.Documents.Open('{docx}'); "
            f"$d.SaveAs([string]'{pdf}',17); $d.Close(); $w.Quit()"
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=False)
    print("OK", pdf.name if pdf.exists() else docx.name)
    return pdf


def build_answer_page(title: str, lines: list, *, one_page: bool = True):
    doc = tight_doc(margin=1.3 if one_page else 1.5)
    add_p(doc, "语文书桌 · 参考答案（做完再看）", size=8, bold=True, color=BRAND_ORANGE_YELLOW, center=True, after=1)
    add_p(doc, title, size=13, bold=True, color=BRAND_ORANGE_RED, center=True, after=1, font="黑体")
    add_p(doc, "单独答案页 · 尽量一页打完　|　先做卷再对答案", size=8, center=True, after=4, color=BRAND_DEEP)
    for item in lines:
        if isinstance(item, tuple) and item and item[0] == "h":
            add_p(doc, item[1], size=10, bold=True, color=BRAND_ORANGE_RED, before=4, after=1)
        else:
            add_p(doc, str(item), size=9.5, after=1)
    add_p(doc, "□已对答案　□错题已入档", size=9, color=BRAND_DEEP, before=6)
    return doc


def main():
    OUT_SA.mkdir(parents=True, exist_ok=True)
    OUT_FA.mkdir(parents=True, exist_ok=True)

    sprint_ans = {}
    for uid, meta in SPRINT_ANSWERS.items():
        stem = f"{uid.upper()}-sprint-answers"
        doc = build_answer_page(meta["title"], meta["lines"], one_page=True)
        save_pair(doc, OUT_SA, stem)
        sprint_ans[uid] = f"printables/sprint-answers/{stem}.pdf"
        # md sidecar
        md_lines = []
        for it in meta["lines"]:
            if isinstance(it, tuple):
                md_lines.append(f"## {it[1]}")
            else:
                md_lines.append(it)
        (ROOT / "answers" / f"{uid}-sprint-参考答案.md").write_text(
            f"# {meta['title']}\n\n> 对应单元冲刺卷\n\n" + "\n\n".join(md_lines) + "\n",
            encoding="utf-8",
        )

    full_ans = {}
    stems = {
        "u1": "u01-full-answers",
        "u2": "u02-full-answers",
        "u3": "u03-full-answers",
        "u4": "u04-full-answers",
        "u5": "u05-full-answers",
        "u6": "u06-full-answers",
        "u7": "u07-full-answers",
        "u8": "u08-full-answers",
    }
    for uid, meta in FULL_ANSWERS.items():
        doc = build_answer_page(meta["title"], meta["lines"], one_page=True)
        save_pair(doc, OUT_FA, stems[uid])
        full_ans[uid] = f"printables/full-answers/{stems[uid]}.pdf"

    index = {}
    if INDEX.exists():
        index = json.loads(INDEX.read_text(encoding="utf-8"))
    index["sprintAnswers"] = sprint_ans
    index["fullAnswers"] = full_ans
    for key in ("sprint", "full", "sprintAnswers", "fullAnswers"):
        if key in index and isinstance(index[key], dict):
            index[key] = {k: str(v).replace("\\", "/") for k, v in index[key].items()}
    # ensure full/sprint ascii paths remain
    index.setdefault("sprint", {})
    index.setdefault("full", {})
    index["sprint"].update(
        {
            "u1": "printables/sprint/U1-sprint.pdf",
            "u2": "printables/sprint/U2-sprint.pdf",
            "u3": "printables/sprint/U3-sprint.pdf",
        }
    )
    index["full"].update(
        {
            "u1": "printables/full/u01-full.pdf",
            "u2": "printables/full/u02-full.pdf",
            "u3": "printables/full/u03-full.pdf",
            "u4": "printables/full/u04-full.pdf",
            "u5": "printables/full/u05-full.pdf",
            "u6": "printables/full/u06-full.pdf",
            "u7": "printables/full/u07-full.pdf",
            "u8": "printables/full/u08-full.pdf",
        }
    )
    INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("index fullAnswers", full_ans)

    (OUT_SA / "README.md").write_text("# 单元冲刺 · 答案（A4 · 一页）\n", encoding="utf-8")
    (OUT_FA / "README.md").write_text("# 完整摸底卷 · 答案（A4 · 尽量一页）\n", encoding="utf-8")


if __name__ == "__main__":
    main()
