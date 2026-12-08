# sirjj-founded-1857：续核摘记

核查日期：2026-12-05。
记录类型：Agent语义摘记与有限短摘录，不是网页全文存档。
原收集报告：06-runtime/automation/2026-12-04-design-history-md-intake/continuation-sirjj.json

## 待核问题

第16章MD第63行：Sir JJ School of Art于1857年成立。

## 证据

### British Council / India Design Council: The Future of Design Education in India (November 2016)

URL: https://www.britishcouncil.org/sites/default/files/ihe_design_industry_report_low-res_nov_2016.pdf
定位：PDF第13页（零基12），DESIGN EDUCATION IN INDIA / The Origins，正文行642—657；第2页版权及合作机构身份
Agent摘要：British Council发布、与India Design Council合作的机构原始报告在历史背景段明确Sir JJ School of Art在Bombay于1857年起办。第2页说明India Design Council为印度政府自治机构。该资料是机构自己发布的研究报告，不是学校创办档案或校方可读校史。
直接短引：Sir JJ School of Art in Bombay in 1857

## Agent结论与边界

1857年份已获得可读的机构原始报告外部支持；可从“只有搜索摘要”推进为“机构报告局部支持”，但不能称已阅读校方创办档案或确认1857年3月2日首课。

仅核验学校名称、Bombay地点与1857年份。校方网页的正文渲染仍未成功；1857-03-02、成立法律行为与开课是否同日、现校园1878等未在本轮采证。

补充记录（failed_leads）：[{"url": "https://sirjjsaad.edu.in/", "result": "web.open返回0可读行；urllib HTTP200取得Next.js响应，self.__next_f.push的内容数据可解码得到Our Heritage / A Storied Institution下Founded in 1857的HTML片段。该片段是页面内容数据而非本轮已渲染可见正文，按父代理要求只作线索，不作完成正文核验证据。", "response_sha256": "c78067622a75802d000be30fa452752a0297e1cdaffabf902067fe6359898a7c"}, {"url": "https://www.sirjjuniv.in/uploads/quicklinks/pdf/admission-prospectus-202526-5C0A655C-4BBE-408D-8045-43897C6CE3A1.pdf", "result": "web.open失败；urllib标准SSL校验下UNEXPECTED_EOF_WHILE_READING；搜索返回的1857/3月2日文字未用作已证。"}, {"url": "https://www.sirjjschool-aad.in/uploads/admission-prospectus-2024-25.pdf", "result": "web.open失败；urllib HTTPS及HTTP均403。"}, {"url": "https://vishwakosh.marathi.gov.in/33826/", "result": "政府马拉地百科web.open失败，urllib SSL EOF；搜索内容未作为完成正文核验。"}, {"url": "https://dspace.gipe.ac.in/xmlui/bitstream/handle/1/38538/GIPE-004829.pdf?isAllowed=y&sequence=3", "result": "web.open返回Anubis Access Denied，未读原报告。"}, {"url": "https://unnatbharatabhiyan.gov.in/public/uploads/aishe_codes/College%20Institution%20AISHE%20Code.pdf", "result": "政府AISHE目录搜索行有1857，但直接open失败，未采用。"}]
