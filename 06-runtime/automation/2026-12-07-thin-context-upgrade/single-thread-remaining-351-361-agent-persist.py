from pathlib import Path
import json
W=Path(r'F:\知识蒸馏系统\my-agent\06-runtime\automation\2026-12-07-thin-context-upgrade')
r={351:'战时黑字是多艺术家字样现象，尚未区分独立术语、具体字体家族或历史语境标签。',352:'皮影演出传统与皮制人偶造物混合，未明确wayang kulit对象类型和工艺范围。',353:'白城是1893展场空间集合，须与整届博览会、单体建筑或规划项目区分，当前摘要不足划界。',354:'Bradley只姓与职业群组，Will人物身份及作品、排印与字体角色尚未完整绑定。',355:'Armstrong军工材料以企业为主，自然人William George及具体行为归属未核。',356:'Wooton储物书桌具名，但型号系列、设计者、制造企业与具体实物范围未精确分。',357:'1893芝加哥白城为背景摘要，整届World’s Columbian Exposition正式事件身份与白城空间边界尚未核。',358:'WyndhamLewis具名但与Pound、Blast的写作、编辑和设计贡献未分；独立身份与重复筛查未完成。',359:'《黄书》与Savoy应分别绑定，但损坏并列句法、刊物书目和职务尚无精确补证。',360:'zaum不是普通跨国语言，摘要仅给语言实验概念，术语定义及创作者归属边界仍不足。',361:'Zeppelin在航空摘要未分人物、企业、类型和具体飞艇，不能从名称确定实体类别。'}
d={str(n):dict(verdict='deferred',status='blocked',reason=t+' 第一轮核候选与当前状态，第二轮核语义摘要；两轮仍不足完整对象/版本/类型及重复边界证明，保留defer。') for n,t in r.items()};(W/'single-thread-remaining-351-361-agent-decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('explicit_agent_reasons=11')
