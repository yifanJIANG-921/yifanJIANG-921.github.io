# -*- coding: utf-8 -*-
"""All website content lives here. Edit this file, then run:
    python3 scripts/build.py
which regenerates index.html, pub/index.html and cv/index.html.

Paper fields
  key      short id
  title, authors (plain text; "Yifan Jiang" is auto-bolded, keep * for equal contribution)
  venue    short badge text, e.g. "CVPR 2026 Findings"
  year     int
  kind     "conf" | "journal" | "workshop" | "preprint"
  tags     subset of ["eval", "infer", "train"]
  first    True if first / co-first author
  featured True to show on the home page
  img      thumbnail under assets/paper_image/ (or None)
  note     optional highlight line
  links    ordered list of (label, url)
  github   "owner/repo" for a live star badge (optional)
"""

PROFILE = {
    "name": "Yifan Jiang",
    "name_zh": "江亦凡",
    "title": "Ph.D. Student in Computer Science",
    "affil": "USC Information Sciences Institute",
    "affil_url": "https://www.isi.edu/",
    "location": "Los Angeles, CA",
    "photo": "images/self-photo.png",
    "email": "yjiang44@usc.edu",
    "links": [
        ("Email", "mailto:yjiang44@usc.edu", "mail"),
        ("Google Scholar", "https://scholar.google.com/citations?user=npRM7lYAAAAJ", "scholar"),
        ("GitHub", "https://github.com/1171-jpg", "github"),
        ("Hugging Face", "https://huggingface.co/YifanJ", "hf"),
        ("LinkedIn", "https://www.linkedin.com/in/yifanj921/", "linkedin"),
        ("X / Twitter", "https://x.com/yifanji24618785", "x"),
        ("ORCID", "https://orcid.org/0000-0003-2851-9210", "orcid"),
        ("CV", "cv/", "cv"),
    ],
}

# Fallback numbers; the GitHub Action refreshes data/scholar.json daily.
SCHOLAR_FALLBACK = {"citations": 911, "h_index": 15, "i10_index": 17, "updated": "2026-12-06"}

ABOUT = """
<p>I am a fourth-year Ph.D. student in Computer Science at the
<a href="https://www.isi.edu/">University of Southern California, Information Sciences Institute (USC-ISI)</a>,
advised by <a href="https://www.jaypujara.org/">Prof. Jay Pujara</a> at the
<a href="https://www.isi.edu/centers-ckg/">Center on Knowledge Graphs</a>.
I received my M.S. in Computer Science from USC, advised by <a href="https://www.ilievski.info/">Prof. Filip Ilievski</a>,
and my B.S. from the <a href="https://www.sustech.edu.cn/en/">Southern University of Science and Technology (SUSTech)</a>,
advised by Prof. Xuan Song.</p>

<p>My research focuses on <b>reasoning in large language models and multimodal (image &amp; video) models</b>: whether models truly reason, how they should reason at test time, and how to train them to reason better. I study this from three angles:</p>
"""

PILLARS = [
    ("eval", "Evaluation",
     "Is it reasoning or recall? I build evaluations that separate genuine reasoning from memorization, data contamination and shortcut cues, and test whether models generalize from familiar settings to the unexpected and the entirely novel."),
    ("infer", "Inference",
     "How should models think at test time? I study how models pick out the signals that matter from noise, abstract and reason by analogy, and stay faithful and safe as reasoning unfolds over long, multi-turn interaction."),
    ("train", "Training",
     "How do models learn to reason? I design reinforcement learning algorithms with structured, process-aware rewards: instead of a single outcome score, they credit perception, intermediate reasoning and reflection separately, grounding reasoning in what the model actually perceives so that it transfers beyond the training distribution."),
]

TAG_NAMES = {"eval": "Evaluation", "infer": "Inference", "train": "Training"}

EXPERIENCE = [
    ("Amazon Prime Video", "Research Intern", "May 2026 – Nov 2026", "Seattle, WA", "assets/logos/amazon.com.png",
     'with <a href="https://www.linkedin.com/in/rui-zhao-7855ab26/">Rui Zhao</a>, <a href="https://www.linkedin.com/in/jayakrishnan-unnikrishnan-86b14162/">Jayakrishnan Unnikrishnan</a> and <a href="https://www.linkedin.com/in/rohitguptahpf/">Rohit Gupta</a>'),
    ("Amazon Prime Video", "Research Intern", "May 2025 – Aug 2025", "Seattle, WA", "assets/logos/amazon.com.png",
     'with <a href="https://www.linkedin.com/in/rui-zhao-7855ab26/">Rui Zhao</a> and <a href="https://www.linkedin.com/in/yueying-wang-stat/">Yueying Wang</a>'),
    ("Hippocratic AI", "Research Intern", "May 2024 – Aug 2024", "Palo Alto, CA", "assets/logos/hippocraticai.com.png",
     'with <a href="https://subhomukherjee.com/">Subhabrata Mukherjee</a> and <a href="https://www.linkedin.com/in/kriti-agg/">Kriti Aggarwal</a>'),
    ("USC Information Sciences Institute", "Research Assistant", "May 2022 – Aug 2023", "Los Angeles, CA", "assets/logos/isi.edu.png", ""),
]

EDUCATION = [
    ("University of Southern California", "Ph.D. in Computer Science", "2023 – present", 'GPA 3.75/4.0 · Advisor: <a href="https://www.jaypujara.org/">Jay Pujara</a>'),
    ("University of Southern California", "M.S. in Computer Science (Honor Program)", "2022 – 2023", 'GPA 3.9/4.0 · Advisor: <a href="https://www.ilievski.info/">Filip Ilievski</a>'),
    ("Southern University of Science and Technology", "B.S. in Computer Science", "2017 – 2021", 'Advisor: <a href="https://sai.jlu.edu.cn/info/1094/4545.htm">Xuan Song</a>'),
    ("University of California, Berkeley", "Exchange Program in Computer Science", "Spring 2020", ""),
]

# (date, html). Newest first. Paper titles in <b>.
NEWS = [
    ("2026-11", 'Released <a href="https://arxiv.org/abs/2611.03634"><b>WebHarbor</b></a>, 153 dockerized real-website environments for evaluating and training GUI agents (core contributor).'),
    ("2026-09", '<a href="https://arxiv.org/abs/2609.04298"><b>Harbor Adapters &amp; Harbor-Index</b></a> accepted to <span class="v">NeurIPS 2026</span> Datasets &amp; Benchmarks.'),
    ("2026-08", 'First-author paper <a href="https://arxiv.org/abs/2606.14240"><b>AFFORDANCE20Q</b></a> accepted to <span class="v">EMNLP 2026 Findings</span>.'),
    ("2026-07", 'Serving as an <b>Area Chair</b> for <span class="v">EMNLP 2026</span> — my first time in this role.'),
    ("2026-06", 'Invited talk on video understanding at <b>GMI Cloud × NVIDIA Night</b> (<a href="https://www.linkedin.com/feed/update/urn:li:ugcPost:7468904814178000896/">post</a>).'),
    ("2026-05", 'Started my third research internship, returning to <b>Amazon Prime Video</b>.'),
    ("2026-02", 'First-author paper <a href="https://openaccess.thecvf.com/content/CVPR2026F/html/Jiang_VIDEOP2R_Video_Understanding_from_Perception_to_Reasoning_CVPRF_2026_paper.html"><b>VIDEOP2R</b></a> accepted to <span class="v">CVPR 2026 Findings</span>.'),
    ("2025-11", '<a href="https://huggingface.co/papers/2511.11113"><b>VIDEOP2R</b></a> ranked <b>#1 Paper of the Day</b> on Hugging Face Daily Papers.'),
    ("2025-10", '<a href="https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Engage_for_All_Making_Ordinary_Image_Descriptions_Appealing_Again_ICCV_2025_paper.html"><b>Engage for All</b></a> accepted to <span class="v">ICCV 2025</span>.'),
    ("2025-09", '<a href="https://arxiv.org/abs/2506.01713"><b>SRPO</b></a> accepted to <span class="v">NeurIPS 2025</span>.'),
    ("2025-08", '<a href="https://aclanthology.org/2025.emnlp-main.511"><b>Data-contamination survey</b></a> accepted to <span class="v">EMNLP 2025</span> (main).'),
    ("2025-08", 'Invited talk on abstract reasoning at the <b>Salesforce AI Research Future Forum</b> (<a href="https://www.linkedin.com/feed/update/urn:li:activity:7363972366336421888/">post</a>).'),
    ("2025-05", 'First-author paper <a href="https://aclanthology.org/2025.findings-acl.1311"><b>Red Queen</b></a> accepted to <span class="v">ACL 2025 Findings</span>.'),
    ("2025-05", 'Started my second research internship at <b>Amazon Prime Video</b>, working on video understanding.'),
    ("2024-12", '<a href="https://doi.org/10.1609/aaai.v39i4.32464"><b>COLUMBUS</b></a> accepted to <span class="v">AAAI 2025</span>.'),
    ("2024-10", 'First-author paper <a href="https://proceedings.neurips.cc/paper_files/paper/2024/hash/529d8b3a23991e83db07f21727256374-Abstract-Datasets_and_Benchmarks_Track.html"><b>MARVEL</b></a> accepted to <span class="v">NeurIPS 2024</span> Datasets &amp; Benchmarks.'),
    ("2024-09", 'Our rebus-puzzle research is featured in <a href="https://www.bbc.com/future/article/20240912-what-riddles-teach-us-about-the-human-mind"><b>BBC Future</b></a>.'),
    ("2024-07", '<a href="https://arxiv.org/abs/2401.12117"><b>Nonverbal abstract reasoning with MLLMs</b></a> accepted to <span class="v">COLM 2024</span>.'),
    ("2024-05", 'Started my first research internship at <b>Hippocratic AI</b>, working on LLM safety.'),
    ("2024-04", '<a href="https://doi.org/10.1162/tacl_a_00688"><b>ARN</b></a> accepted to <span class="v">TACL</span>.'),
    ("2024-03", 'First-author paper <a href="https://aclanthology.org/2024.semeval-1.274"><b>SemEval-2024 Task 9</b></a> accepted to <span class="v">SemEval @ NAACL 2024</span>.'),
    ("2023-11", '<a href="https://openaccess.thecvf.com/content/WACV2024/html/Chhikara_FIRE_Food_Image_to_REcipe_Generation_WACV_2024_paper.html"><b>FIRE</b></a> accepted to <span class="v">WACV 2024</span>.'),
    ("2023-10", 'First-author paper <a href="https://aclanthology.org/2023.emnlp-main.885"><b>BRAINTEASER</b></a> accepted to <span class="v">EMNLP 2023</span>.'),
    ("2023-07", 'First-author paper <a href="https://doi.org/10.3233/FAIA230391"><b>Transferring Procedural Knowledge</b></a> accepted to <span class="v">ECAI 2023</span> (oral).'),
]

MEDIA = [
    # (source, title, date, url, [(also-on label, url), ...])
    ("Synced (机器之心)", "Latest survey on VLM memory: understanding memory through When, Where, What and How (our VLM memory taxonomy)", "2026-11",
     "https://mp.weixin.qq.com/s/furrdf9a41nhSeW_W04F7Q",
     [("Tencent News", "https://news.qq.com/rain/a/20261116A08M2X00"), ("Zhihu", "https://zhuanlan.zhihu.com/p/2105690638436004365"), ("NetEase", "https://m.163.com/tech/article/LBS3RIBP0511AQHO.html"),
      ("Toutiao", "https://www.toutiao.com/article/7708646595432153615/")]),
    ("BBC Future", "When robots can't riddle: what puzzles reveal about the depths of our own minds (our rebus study, COLUMBUS)", "2024-09",
     "https://www.bbc.com/future/article/20240912-what-riddles-teach-us-about-the-human-mind",
     [("24horas (Spanish)", "https://www.24horas.cl/internacional/noticias-bbc/acertijos-humanos-inteligencia-artificial"),
      ("Correio Braziliense (Portuguese)", "https://www.correiobraziliense.com.br/mundo/2024/10/amp/6958600-por-que-robos-nao-conseguem-resolver-charadas.html"),
      ("021.rs (Serbian)", "https://www.021.rs/story/BBC/414663/Robot-ili-covek-Ko-bolje-resava-zagonetke.html")]),
    ("ScienceDaily", "Can advanced AI solve visual puzzles and perform abstract reasoning? (our COLM 2024 study)", "2024-10",
     "https://sciencedaily.com/releases/2024/10/241009183543.htm",
     [("EurekAlert", "https://www.eurekalert.org/news-releases/1060814"),
      ("Neuroscience News", "https://neurosciencenews.com/ai-abstract-reasoning-27829/")]),
    ("USC Viterbi News", "Does ChatGPT Belong in Mensa? (nonverbal abstract reasoning in MLLMs)", "2024-10",
     "https://viterbischool.usc.edu/news/2024/10/does-chatgpt-belong-in-mensa/", []),
    ("Hugging Face", "#1 Paper of the Day: VIDEOP2R (113 upvotes)", "2025-11", "https://huggingface.co/papers/2511.11113", []),
    ("Medium", "Beyond the black box: how VIDEOP2R decouples perception from reasoning to revolutionize video AI", "2025-11",
     "https://medium.com/@jenray1986/beyond-the-black-box-how-videop2r-decouples-perception-from-reasoning-to-revolutionize-video-ai-c4881c43f0ef", []),
    ("Daily Paper Cast (podcast)", "Episode on VIDEOP2R: Video Understanding from Perception to Reasoning", "2025-11", "https://share.transistor.fm/s/62f92c1a", []),
    ("ISI News", "ISI at ACL 2025: Red Queen and multi-turn jailbreak risks", "2025-07", "https://www.isi.edu/news/79180/isi-at-acl-2025/", []),
    ("TechWalker (科技行者)", "SRPO: reflection-aware RL for multimodal reasoning (Chinese coverage)", "2025-06",
     "https://www.techwalker.com/2025/0605/3167294.shtml",
     [("Tencent News", "https://news.qq.com/rain/a/20250605A07UJP00"), ("NetEase", "https://m.163.com/dy/article/K1B1BD0205118UGF.html")]),
    ("QbitAI (量子位)", "First full-stack LLM safety survey (Chinese coverage of our Full Stack Safety survey)", "2025-04", "https://hub.baai.ac.cn/view/45238", []),
    ("USC Viterbi / ISI News", "USC @ EMNLP 2023: BRAINTEASER", "2023-12", "https://www.isi.edu/news/61956/usc-emnlp-2023/", []),
]

TALKS = [
    ("GMI Cloud × NVIDIA Night", "Video understanding from perception to reasoning", "2026-06",
     "https://www.linkedin.com/feed/update/urn:li:ugcPost:7468904814178000896/"),
    ("Salesforce AI Research Future Forum", "Abstract reasoning in multimodal models", "2025-08",
     "https://www.linkedin.com/feed/update/urn:li:activity:7363972366336421888/"),
]

SERVICE = [
    ("Organizer", "SemEval-2024 Task 9 @ NAACL 2024 · Task Organizer &amp; Track Manager"),
    ("Area Chair", "EMNLP 2026"),
    ("Conference Reviewer", "NeurIPS 2025, 2026 · CVPR 2026 · ECCV 2026 · ICLR 2025 · ACL Rolling Review 2025 · COLING 2025 (main &amp; demo) · LREC 2026 · LREC-COLING 2024 · SemEval @ NAACL 2024 · IEEE SSCI 2025 · Neurosymbolic AI 2026"),
    ("Workshop Reviewer", "MAR @ NeurIPS 2025 · RSI @ ICLR 2026 · UniMUG @ WACV 2027 · Analogy-ANGLE 2024, 2025"),
]

HONORS = [
    ("2023", "ISI Distinguished Graduate Student Researcher Fellowship Award, USC"),
    ("2022", "Computer Science Honor Program, USC"),
]

P = "assets/paper_image/"
PAPERS = [
    # ---------------- 2026 ----------------
    dict(key="harbor", short="Harbor-Index", year=2026, kind="conf", venue="NeurIPS 2026 D&B", tags=["eval", "train"], first=False, featured=False,
         title="Harbor Adapters and Harbor-Index: Infrastructure and a Curated Meta-Dataset for Large-Scale Agentic Evaluation",
         authors="Harbor Team (126 authors), including Yifan Jiang", img=P + "harbor.png",
         links=[("Paper", "https://arxiv.org/abs/2609.04298"), ("Code", "https://github.com/harbor-framework/harbor"),
                ("HF", "https://huggingface.co/papers/2609.04298")], github="harbor-framework/harbor"),
    dict(key="aff20q", short="AFFORDANCE20Q", year=2026, kind="conf", venue="EMNLP 2026 Findings", tags=["eval", "infer"], first=True, featured=True,
         title="AFFORDANCE20Q: Evaluating Affordance Reasoning from Physical Properties",
         authors="Yifan Jiang, Meige Yang, Zitong Li, Jay Pujara", img=P + "teaser.png",
         links=[("Paper", "https://arxiv.org/abs/2606.14240"), ("Code", "https://github.com/1171-jpg/Affordance20Q"),
                ("HF", "https://huggingface.co/papers/2606.14240")]),
    dict(key="videop2r", short="VIDEOP2R", year=2026, kind="conf", venue="CVPR 2026 Findings", tags=["train"], first=True, featured=True,
         title="VIDEOP2R: Video Understanding from Perception to Reasoning",
         authors="Yifan Jiang, Yueying Wang, Rui Zhao, Toufiq Parag, Zhimin Chen, Zhenyu Liao, Jayakrishnan Unnikrishnan",
         img=P + "videop2r.png", note="#1 Paper of the Day on Hugging Face Daily Papers",
         links=[("Paper", "https://openaccess.thecvf.com/content/CVPR2026F/html/Jiang_VIDEOP2R_Video_Understanding_from_Perception_to_Reasoning_CVPRF_2026_paper.html"),
                ("arXiv", "https://arxiv.org/abs/2511.11113"), ("Project", "https://videop2r.github.io/videop2r/"),
                ("Code", "https://github.com/1171-jpg/videop2r"), ("Dataset", "https://huggingface.co/datasets/YifanJ/VideoP2R"), ("HF", "https://huggingface.co/papers/2511.11113")]),
    # ---------------- 2025 ----------------
    dict(key="engage", short="Engage-for-All", year=2025, kind="conf", venue="ICCV 2025", tags=["infer", "train"], first=False, featured=False,
         title="Engage for All: Making Ordinary Image Descriptions Appealing Again!",
         authors="Yuyan Chen, Yifan Jiang, Li Zhou, Jinghan Cao, Yu Guan, Ming Yang, Qingpei Guo", img=P + "charmnet.jpg",
         links=[("Paper", "https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Engage_for_All_Making_Ordinary_Image_Descriptions_Appealing_Again_ICCV_2025_paper.html"),
                ("Code", "https://github.com/Yukyin/AppealImage")]),
    dict(key="srpo", short="SRPO", year=2025, kind="conf", venue="NeurIPS 2025", tags=["train"], first=False, featured=False,
         title="SRPO: Enhancing Multimodal LLM Reasoning via Reflection-Aware Reinforcement Learning",
         authors="Zhongwei Wan, Zhihao Dou, Che Liu, Yu Zhang, Dongfei Cui, Qinjian Zhao, Hui Shen, Jing Xiong, Yi Xin, Yifan Jiang, Chaofan Tao, Yangfan He, Mi Zhang, Shen Yan",
         img=P + "srpo.png",
         links=[("Paper", "https://arxiv.org/abs/2506.01713"), ("Project", "https://srpo.pages.dev/"),
                ("Code", "https://github.com/SUSTechBruce/SRPO_MLLMs"), ("HF", "https://huggingface.co/papers/2506.01713")],
         github="SUSTechBruce/SRPO_MLLMs"),
    dict(key="contam", survey=True, short="Dynamic Eval", year=2025, kind="conf", venue="EMNLP 2025", tags=["eval", "train"], first=False, featured=False,
         title="Benchmarking Large Language Models Under Data Contamination: A Survey from Static to Dynamic Evaluation",
         authors="Simin Chen, Yiming Chen, Zexin Li, Yifan Jiang, Zhongwei Wan, Yixin He, Dezhi Ran, Tianle Gu, Haizhou Li, Tao Xie, Baishakhi Ray",
         img=P + "data_contamination.jpg",
         links=[("Paper", "https://aclanthology.org/2025.emnlp-main.511"), ("arXiv", "https://arxiv.org/abs/2502.17521"),
                ("Code", "https://github.com/SeekingDream/Static-to-Dynamic-LLMEval")],
         github="SeekingDream/Static-to-Dynamic-LLMEval"),
    dict(key="redqueen", short="Red Queen", year=2025, kind="conf", venue="ACL 2025 Findings", tags=["eval", "infer", "train"], first=True, featured=True,
         title="Red Queen: Exposing Latent Multi-Turn Risks in Large Language Models",
         authors="Yifan Jiang, Kriti Aggarwal, Tanmay Laud, Kashif Munir, Jay Pujara, Subhabrata Mukherjee",
         img=P + "red_queen_image.png",
         links=[("Paper", "https://aclanthology.org/2025.findings-acl.1311"), ("arXiv", "https://arxiv.org/abs/2409.17458"),
                ("Project", "https://redqueen1011.github.io/"), ("Code", "https://github.com/kriti-hippo/red_queen"),
                ("Dataset", "https://huggingface.co/datasets/YifanJ/Red_Queen")], github="kriti-hippo/red_queen"),
    dict(key="columbus", short="COLUMBUS", year=2025, kind="conf", venue="AAAI 2025", tags=["eval", "infer"], first=False, featured=False,
         title="COLUMBUS: Evaluating COgnitive Lateral Understanding through Multiple-choice reBUSes",
         authors="Koen Kraaijveld, Yifan Jiang, Kaixin Ma, Filip Ilievski", img=P + "columbus_image.png",
         note="Featured in BBC Future",
         links=[("Paper", "https://doi.org/10.1609/aaai.v39i4.32464"), ("arXiv", "https://arxiv.org/abs/2409.04053"),
                ("Project", "https://columbus-vqa.github.io/"), ("Code", "https://github.com/koen-47/COLUMBUS"),
                ("Dataset", "https://huggingface.co/datasets/koen-47/COLUMBUS"),
                ("BBC", "https://www.bbc.com/future/article/20240912-what-riddles-teach-us-about-the-human-mind")]),
    # ---------------- 2024 ----------------
    dict(key="marvel", short="MARVEL", year=2024, kind="conf", venue="NeurIPS 2024 D&B", tags=["eval", "infer"], first=True, featured=True,
         title="MARVEL: Multidimensional Abstraction and Reasoning through Visual Evaluation and Learning",
         authors="Yifan Jiang*, Jiarui Zhang*, Kexuan Sun*, Zhivar Sourati, Kian Ahrabian, Kaixin Ma, Filip Ilievski, Jay Pujara",
         img=P + "marvel_image.png",
         links=[("Paper", "https://proceedings.neurips.cc/paper_files/paper/2024/hash/529d8b3a23991e83db07f21727256374-Abstract-Datasets_and_Benchmarks_Track.html"),
                ("arXiv", "https://arxiv.org/abs/2404.13591"), ("Project", "https://marvel770.github.io/"),
                ("Code", "https://github.com/1171-jpg/MARVEL_AVR"), ("Dataset", "https://huggingface.co/datasets/kianasun/MARVEL"),
                ("Slides", "https://neurips.cc/media/neurips-2024/Slides/97456.pdf")], github="1171-jpg/MARVEL_AVR"),
    dict(key="curious", short="Nonverbal AVR", year=2024, kind="conf", venue="COLM 2024", tags=["eval", "infer"], first=False, featured=False,
         title="The Curious Case of Nonverbal Abstract Reasoning with Multi-Modal Large Language Models",
         authors="Kian Ahrabian*, Zhivar Sourati*, Kexuan Sun*, Jiarui Zhang, Yifan Jiang, Fred Morstatter, Jay Pujara",
         img=P + "colm_image_1.png", note="Covered by ScienceDaily, EurekAlert and USC Viterbi News",
         links=[("Paper", "https://arxiv.org/abs/2401.12117"), ("HF", "https://huggingface.co/papers/2401.12117")]),
    dict(key="semeval", short="SemEval-2024 Task 9", year=2024, kind="workshop", venue="SemEval @ NAACL 2024", tags=["eval"], first=True, featured=True,
         title="SemEval-2024 Task 9: BRAINTEASER: A Novel Task Defying Common Sense",
         authors="Yifan Jiang, Filip Ilievski, Kaixin Ma", img=P + "semeval_results.png",
         note="Shared task co-located with NAACL 2024 (task organizer) · 182 teams, 483 submissions",
         links=[("Paper", "https://aclanthology.org/2024.semeval-1.274"), ("arXiv", "https://arxiv.org/abs/2404.16068"),
                ("Website", "https://brainteasersem.github.io/"), ("Code", "https://github.com/1171-jpg/BrainTeaser"), ("Dataset", "https://huggingface.co/datasets/YifanJ/BRAINTEASER")]),
    dict(key="arn", short="ARN", year=2024, kind="journal", venue="TACL 2024", tags=["eval", "infer"], first=False, featured=False,
         title="ARN: Analogical Reasoning on Narratives",
         authors="Zhivar Sourati, Filip Ilievski, Pia Sommerauer, Yifan Jiang", img=P + "arn_image.png",
         links=[("Paper", "https://doi.org/10.1162/tacl_a_00688"), ("arXiv", "https://arxiv.org/abs/2310.00996"),
                ("Data", "https://zenodo.org/records/11044026")]),
    dict(key="trafps", short="TrafPS", year=2024, kind="journal", venue="Computational Visual Media 2024", tags=["infer"], first=False, featured=False,
         title="TrafPS: A Shapley-based Visual Analytics Approach to Interpret Traffic",
         authors="Zezheng Feng, Yifan Jiang, Hongjun Wang, Zipei Fan, Yuxin Ma, Shuang-Hua Yang, Huamin Qu, Xuan Song",
         img=P + "trafps_image.png",
         links=[("Paper", "https://doi.org/10.1007/s41095-023-0351-7"), ("arXiv", "https://arxiv.org/abs/2403.04812")]),
    dict(key="fire", short="FIRE", year=2024, kind="conf", venue="WACV 2024", tags=["train"], first=False, featured=False,
         title="FIRE: Food Image to REcipe Generation",
         authors="Prateek Chhikara, Dhiraj Chaurasia, Yifan Jiang, Omkar Masur, Filip Ilievski", img=P + "fire_image.png",
         links=[("Paper", "https://openaccess.thecvf.com/content/WACV2024/html/Chhikara_FIRE_Food_Image_to_REcipe_Generation_WACV_2024_paper.html"),
                ("arXiv", "https://arxiv.org/abs/2308.14391"), ("Code", "https://github.com/prateekchhikara/FIRE")]),
    # ---------------- 2023 ----------------
    dict(key="brainteaser", short="BRAINTEASER", year=2023, kind="conf", venue="EMNLP 2023", tags=["eval"], first=True, featured=True,
         title="BRAINTEASER: Lateral Thinking Puzzles for Large Language Models",
         authors="Yifan Jiang, Filip Ilievski, Kaixin Ma, Zhivar Sourati", img=P + "brain_teaser_image.png",
         links=[("Paper", "https://aclanthology.org/2023.emnlp-main.885"), ("arXiv", "https://arxiv.org/abs/2310.05057"),
                ("Code", "https://github.com/1171-jpg/BrainTeaser"), ("Dataset", "https://huggingface.co/datasets/YifanJ/BRAINTEASER")], github="1171-jpg/BrainTeaser"),
    dict(key="leap", short="LEAP", year=2023, kind="conf", venue="ECAI 2023 (Oral)", tags=["train"], first=True, featured=False,
         title="Transferring Procedural Knowledge across Commonsense Tasks",
         authors="Yifan Jiang, Filip Ilievski, Kaixin Ma", img=P + "leap_image.png",
         note="Also presented at WNU @ ACL 2023",
         links=[("Paper", "https://doi.org/10.3233/FAIA230391"), ("arXiv", "https://arxiv.org/abs/2304.13867"),
                ("Code", "https://github.com/1171-jpg/LEAP")]),
    # ---------------- Preprints ----------------
    dict(key="webharbor", short="WebHarbor", year=2026, kind="preprint", venue="Preprint 2026", tags=["eval", "train"], first=False, featured=False,
         title="WebHarbor: Docking Real Websites for Evolving GUI Agent Environments",
         authors="WebHarbor Team (57 authors); Yifan Jiang as core contributor", img=P + "webharbor.png",
         links=[("Paper", "https://arxiv.org/abs/2611.03634"), ("Code", "https://github.com/aiming-lab/WebHarbor"),
                ("HF", "https://huggingface.co/papers/2611.03634")], github="aiming-lab/WebHarbor"),
    dict(key="orgdesign", short="Agent Org Design", year=2026, kind="preprint", venue="Preprint 2026", tags=["infer"], first=False, featured=False,
         title="Automated Multi-Agent Organization Design: From Architecture Search to Organizational Learning",
         authors="Shao-Jun Xia, Yuner Zhang, Huixin Zhang, Di Wang, Yifan Jiang, Liangxi Liu", img=P + "orgdesign.png",
         links=[("Paper", "https://arxiv.org/abs/2610.27531")]),
    dict(key="structmap", short="Structural Mapping", year=2026, kind="preprint", venue="Preprint 2026", tags=["infer"], first=False, featured=False,
         title="Enhancing Structural Mapping with LLM-derived Abstractions for Analogical Reasoning in Narratives",
         authors="Mohammadhossein Khojasteh, Yifan Jiang, Stefano De Giorgis, Frank van Harmelen, Filip Ilievski", img=P + "structmap.jpg",
         links=[("Paper", "https://arxiv.org/abs/2603.29997")]),
    dict(key="vlmmem", server="Preprints", short="VLM Memory Taxonomy", year=2026, kind="preprint", venue="Preprint 2026", tags=["infer"], first=False, featured=False,
         title="Memory in Vision-Language Models: Taxonomy, Mechanisms, and Applications",
         authors="Shao-Jun Xia, Yizhuo He, Jiashen Liu, Yuner Zhang, Yifan Jiang, Xiaoyang Chen, Liangxi Liu, Chenwen Luo, Jinbao Wang", img=P + "vlmmem.jpg",
         note="Covered by Synced (机器之心)",
         links=[("Paper", "https://www.preprints.org/manuscript/202607.1539"), ("Code", "https://github.com/Xzcv-hub/Awesome-Memory-in-VLM"), ("Synced", "https://mp.weixin.qq.com/s/furrdf9a41nhSeW_W04F7Q")]),
    dict(key="halluc", server="SSRN", short="Hallucination Taxonomy", year=2025, kind="preprint", venue="Preprint 2025", tags=["eval", "infer"], first=True, featured=False,
         title="Rethinking Hallucinations in LLMs, VLMs, and MLLMs: A Cognitive-Inspired Taxonomy and Survey",
         authors="Shao-Jun Xia*, Yifan Jiang*, Xiaoyang Chen, Yizhuo He, Zitong Li, Zhongwei Wan, Anlan Sun, Hao Zheng, Jay Pujara", img=P + "halluc.jpg",
         links=[("Paper", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5731427")]),
    dict(key="optics", short="OPTICS", year=2025, kind="preprint", venue="Preprint 2025", tags=["eval"], first=False, featured=False,
         title="A Study of Commonsense Reasoning over Visual Object Properties (OPTICS, formerly ORBIT)",
         authors="Abhishek Kolari, Mohammadhossein Khojasteh, Yifan Jiang, Floris den Hengst, Filip Ilievski",
         img=P + "orbit-tax-500_page-0001.jpg",
         links=[("Paper", "https://arxiv.org/abs/2508.10956"), ("Code", "https://github.com/AbhishekKolari/OPTICS"),
                ("Dataset", "https://huggingface.co/datasets/Abk802/OPTICS")]),
    dict(key="fullstack", short="Full-Stack Safety", year=2025, kind="preprint", venue="Preprint 2025", tags=["eval", "train"], first=False, featured=False,
         title="A Comprehensive Survey in LLM(-Agent) Full Stack Safety: Data, Training and Deployment",
         authors="Kun Wang, Guibin Zhang, Zhenhong Zhou, et al. (103 authors), including Yifan Jiang", img=P + "Agent.png",
         links=[("Paper", "https://arxiv.org/abs/2504.15585"), ("HF", "https://huggingface.co/papers/2504.15585")]),
]
