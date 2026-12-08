---
title: "解决 Telegram 文件下载失败：一次 SSRF 安全策略配置踩坑记录"
pubDatetime: "2026-04-14T22:25:49+08:00"
description: "从 Gateway 的拦截日志区分 Telegram 附件下载中的网络与策略问题。"
slug: "20260414-jie-jue-telegram-wen-jian-xia-zai-shi-bai-yi-ci-ssrf-an-quan-ce-lue-pei-zhi-cai-keng-ji-lu"
legacyPath: "/2026/04/14/20260414-jie-jue-telegram-wen-jian-xia-zai-shi-bai-yi-ci-ssrf-an-quan-ce-lue-pei-zhi-cai-keng-ji-lu/"
tags: ["Linux"]
categories: ["运维"]
topic: "devops"
recordedOn: "2026-04-14"
retrospective: false
---

Telegram 文件下载失败时，聊天消息仍然能收到。问题只出现在处理附件这一步。Gateway 日志显示，附件下载请求被出站安全策略拦住了。这个信号比“Telegram 不通”具体得多。

## 怎么区分网络和策略问题

我会先拆开两条链路看：消息是否已经送达，服务是否实际尝试获取附件。如果消息正常、附件下载又有明确的策略拦截记录，就应该先查看官方接口域名、实际请求目标、DNS 解析和代理配置。别在不确定原因时反复重启。

## 怎么验收修复

用一个已知合法的附件验证下载，再核对出站请求是否符合平台规定。有自己的代理或网络出口时，额外确认部署环境和本机的解析结果是一致的。能下载只是第一项，原有安全限制仍然生效也要验收。

这次排查给我留下来的习惯是：看到“下载失败”，先找请求在哪一层停了。日志里如果已经给出了拦截理由，就沿着那条线往下查。
