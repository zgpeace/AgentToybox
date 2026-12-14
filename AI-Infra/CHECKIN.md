# 每日打卡 · Study log

**建议只保留一条可以复查的证据。** 学习进度可以不同步，不需要补齐漏掉的日期。

## [网页打卡 · GitHub Pages](https://zgpeace.github.io/ai-infra/)

从日历选择任务，点击「完成打卡」并填写实际学习时间与心得。可以补记、编辑、撤销或从下一个未完成任务继续。

- 日历标注任务所属日期，连续天数按实际打卡日期计算，同天多项只算一天。计时器仅用于本次页面学习，刷新会重置，保存打卡时请填写实际分钟数。
- 记录保存在当前浏览器的本地存储。网页不会把记录发回仓库；使用共享电脑或无痕浏览请注意隐私和数据丢失风险。
- 换设备请先导出 JSON，再在另一台设备用「记录管理」导入。按任务编号合并，已有记录优先。脚本的 checkins.jsonl 也能导入，缺少时长的旧记录不计小时。网页和脚本各自保存，需要手动迁移。
- 页面按阶段从本仓库读取计划，加载失败时使用发布时的内置版本。想分享学习证据时请手动选择下面的公开渠道。
- [网页源代码](https://github.com/zgpeace/zgpeace.github.io/tree/master/ai-infra) 与 [课程源文件](plan/) 分开维护。网页改进请提交到前者，学习任务和资源更新请提交到本仓库。

## 手机或纸笔

复制到自己的笔记、Fork 或团队月度 Issue。共享目录中请勿直接勾选公共任务。

```md
D___ · 日期 · 实际分钟数
今天验证了什么？
证据（命令、数字、图或提交链接）：
结果属于 实测 / 模拟 / 文献复核 / 尚未验证：
还不确定的地方：
下一步：
```

如果你希望别人给反馈，可以[在 GitHub 新建公开月度打卡帖](https://github.com/zgpeace/AgentToybox/issues/new?title=%5BAI+Infra%5D+%E6%88%91%E7%9A%84%E5%AD%A6%E4%B9%A0%E8%AE%B0%E5%BD%95+%C2%B7+%E8%AF%B7%E5%A1%AB%E5%86%99%E6%9C%88%E4%BB%BD&body=%E6%AF%8F%E4%BA%BA%E6%AF%8F%E6%9C%88%E4%B8%80%E6%9D%A1%EF%BC%8C%E6%8E%A5%E4%B8%8B%E6%9D%A5%E6%8C%89%E5%A4%A9%E8%AF%84%E8%AE%BA%E5%8D%B3%E5%8F%AF%E3%80%82%E8%AF%B7%E5%8B%BF%E4%B8%8A%E4%BC%A0%E6%95%8F%E6%84%9F%E6%95%B0%E6%8D%AE%E3%80%82%0A%0A%E6%9C%AC%E6%9C%88%E7%9B%AE%E6%A0%87%EF%BC%9A%0A%0A-+%5B+%5D+D___+%C2%B7+%E6%97%A5%E6%9C%9F+%C2%B7+%E5%88%86%E9%92%9F%E6%95%B0%0A%0A%E4%BB%8A%E5%A4%A9%E7%9A%84%E8%AF%81%E6%8D%AE%EF%BC%9A%0A%E7%BB%93%E6%9E%9C%E5%B1%9E%E4%BA%8E%E5%AE%9E%E6%B5%8B+%2F+%E6%A8%A1%E6%8B%9F+%2F+%E6%96%87%E7%8C%AE%E5%A4%8D%E6%A0%B8+%2F+%E5%B0%9A%E6%9C%AA%E9%AA%8C%E8%AF%81%EF%BC%9A%0A%E5%BE%85%E8%A7%A3%E9%97%AE%E9%A2%98%EF%BC%9A%0A%E4%B8%8B%E4%B8%80%E6%AD%A5%EF%BC%9A)。先查看是否已有自己的帖子，之后每天在同一帖下评论。提交后内容公开可见。

## 本地记录

在 AI-Infra 目录操作。today 使用电脑本地日期，next 按尚未记录的最小编号前进。即使晚几个月加入，也可从第一天开始。

```bash
python3 study.py today
python3 study.py next
python3 study.py show 1
python3 study.py status
```

学完再执行，例如 `python3 study.py done 1 "模拟中，第 2 条等待 50 ms，执行 8 ms"`。记录保存在用户主目录的 `~/.ai-infra-study/checkins.jsonl`，不上传，不自动公开。每个编号只计一次，备份或更正可以直接编辑该文件。不要提交真实服务地址、凭证、雇主或客户资料。

## 每周回看

- 哪个原先的猜测被证据推翻？
- 别人用我的说明能否复现？缺哪个版本或参数？
- 选一项适合公开的发现，按 [共建说明](CONTRIBUTING.md) 完善文档或测试。
