# 共建 AI Infrastructure · Contributing

欢迎中文和英文贡献。可以只改一道题、复验一条数据，或长期维护一条技术路线。当前目录独立组织，不改变仓库其他模块的维护方式。

[推荐资源](https://github.com/zgpeace/AgentToybox/issues/new?title=%5BAI+Infra%5D+%E6%8E%A8%E8%8D%90%E8%B5%84%E6%BA%90&body=%E6%9D%A5%E6%BA%90%E4%B8%8E%E5%8F%91%E5%B8%83%E6%97%A5%E6%9C%9F%EF%BC%9A%0A%E9%80%82%E7%94%A8%E5%91%A8%E6%AC%A1%E4%B8%8E%E7%89%88%E6%9C%AC%EF%BC%9A%0A35+%E5%88%86%E9%92%9F%E5%8F%AF%E9%AA%8C%E8%AF%81%E7%9A%84%E6%AD%A5%E9%AA%A4%EF%BC%9A%0A%E4%B8%8E%E5%B7%B2%E6%9C%89%E8%B5%84%E6%96%99%E7%9A%84%E5%B7%AE%E5%BC%82%EF%BC%9A) · [报告实验问题](https://github.com/zgpeace/AgentToybox/issues/new?title=%5BAI+Infra%5D+%E6%8A%A5%E5%91%8A%E5%AE%9E%E9%AA%8C%E9%97%AE%E9%A2%98&body=%E5%91%A8%E6%AC%A1%E4%B8%8E%E7%8E%AF%E5%A2%83%EF%BC%9A%0A%E6%9C%80%E5%B0%8F%E5%A4%8D%E7%8E%B0%EF%BC%9A%0A%E9%A2%84%E6%9C%9F%E4%B8%8E%E5%AE%9E%E6%B5%8B%EF%BC%9A%0A) · [认领专题](https://github.com/zgpeace/AgentToybox/issues/new?title=%5BAI+Infra%5D+%E8%AE%A4%E9%A2%86%E4%B8%93%E9%A2%98&body=%E5%B8%8C%E6%9C%9B%E7%BB%B4%E6%8A%A4%E7%9A%84%E6%A8%A1%E5%9D%97%EF%BC%9A%0A%E9%A6%96%E4%B8%AA%E6%94%B9%E8%BF%9B%EF%BC%9A%0A%E5%8F%AF%E6%8A%95%E5%85%A5%E6%97%B6%E9%97%B4%E5%92%8C%E5%A4%8D%E6%9F%A5%E5%91%A8%E6%9C%9F%EF%BC%9A%0A)

## 可以从这三件小事开始

1. W004 新增一条两名 worker 同时空闲时的边界测试，附手算过程。
2. W010 为两段重叠的调用添加时间线，比较首尾时差与各段耗时之和。
3. W016 为审批后的版本变更补一组离线测试，确认审批不会沿用。

## 从提出到合并

- 先查 [已有讨论](https://github.com/zgpeace/AgentToybox/issues?q=is%3Aissue+AI+Infra) 和 [待审 PR](https://github.com/zgpeace/AgentToybox/pulls)。小修可直接提 PR。大改先说明想维护的内容，在 Issue 留言协调，避免重复。
- Fork 后建分支，只改 AI-Infra 下的相关文件。学习任务改 lessons/M*.json，周资料改 lessons/units.json，保留编号和日期。运行 `python3 labs/course.py build` 生成六份计划和实验册。图表改 labs/visuals.js 后，用 `node labs/visuals.js` 重新生成 24 张 SVG。贯穿实验改 labs/agent_replay.py 和对应测试，再重建六册 Notebook。新课优先放入 labs/ 或专题扩展。新增资源标注权威出处、适用周次和练习。
- 在 AI-Infra 内运行 `python3 labs/course.py test`、`python3 -m unittest discover -s labs -v` 和 `python3 study.py check`。新性能结论要有环境、命令、对照、失败数与原始汇总。禁止上传私有数据、认证凭证、未经允许转载的课程答案。
- 提交到 zgpeace/AgentToybox 的 main 分支请求审阅，标题使用 [AI Infra] 加动词和范围。维护者检查来源、复现、正确性和重复项后决定合并。专题认领不自动授予写权限。欢迎在 PR 中互相评审。
- 长期维护者可按月检查自己认领的主题，更新失效链接和版本说明，无法继续时在原 Issue 留下交接信息。资料按价值筛选，不按赞助、热度或链接数量排名。

### PR 说明 / Pull request checklist

- [ ] Scope / 对应周次与解决的问题
- [ ] Source / 原始来源、版本和发布日期
- [ ] Validation / 实际运行过的命令、结果与限制
- [ ] Review / AI 辅助范围和人工复核内容

向其他仓库贡献前，重新核对它的贡献指南和认领状态。先做真实复现，区分自行验证、已提交和已合并。


## 同步打卡站点

在课程目录运行 `python3 labs/course.py build --site /path/to/zgpeace.github.io/ai-infra`。第三方贡献者只需提交课程仓库的变更。站点维护者复核输出的 plan.js、lessons.js、visuals.js，更新 index.html 与 materials.html 的静态资源版本号，再独立发布。该命令不涉及个人记录、早报和仓库权限。

`test` 和 `build` 会执行本地题库里的参考解与断言。对外部提交先审查改动，在隔离环境跑测试。
