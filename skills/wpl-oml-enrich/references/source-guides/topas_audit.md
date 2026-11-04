# 天融信审计系统原始日志说明

来源文档：`1-doc/天融信审计系统日志格式V2.11.pdf`（天融信审计系统日志格式 V2.11）。
传输：Syslog；格式：`key="value"` 键值对，UTF-8 编码；模块名 `recorder` 固定为 `TAW`。

## 拟生成日志类型清单

> 按文档 broad 章节 `5 告警日志`、`6 安全日志` 归类；第 3/4 章审计/系统日志及附录编码表不单独拆为日志类型目录。

| broad 章节 | 原表名 | 日志中文名 | index | recorder | 日志类别（业务初判） |
| --- | --- | --- | --- | --- | --- |
| 5 告警日志 | `topas_audit_alert_log` | 告警日志 | 503 | TAW | 告警日志 |
| 6 安全日志 | `topas_audit_security_log` | 安全日志 | 503 | TAW | 告警日志 |

## 公共格式说明

- 每条日志由多个 `key="value"` 结构组成，字段间以单个空格分隔。
- 字符串 value 含引号时使用 `\"` 转义；空 value 写为 `key=""`。
- 告警日志 = 5.1 公共部分 + 5.2.1 基本列 + 子场景扩展字段；安全日志 = 6.1 公共部分 + 6.2 基本列 + 6.3 网络攻击告警字段。
- 枚举参考：`dev_type` 见附录 1 设备类型编码表；`index` 见附录 2 日志类别编码表；`i_warninglevel` 见附件 3 告警级别编码表；`s_alarm_type`/`s_alarm_subtype` 见附件 5。

# 5 告警日志

- 原表名 / log_type 标识：`topas_audit_alert_log`
- 日志中文名：告警日志
- index：`503`；recorder：`TAW`
- 日志类别（业务初判）：告警日志

## 5.2 告警日志

### 5.1 公共部分

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商标识 | 字符串 | 唯一标识厂商，固定为（天融信\|Topsec） |
| 2 | dev_type | 设备类型 | 数值 | 见附录 1 设备类型编码表 |
| 3 | dev_name | 设备名称 | 字符串 | 唯一标识设备，已注册系统使用PSN码，未注册系统使用默认设备名称（TopsecOS） |
| 4 | dev_ip | 管理地址 | 字符串 | 设备 IP，支持ipv6 |
| 5 | time | 数据发送时间 | 字符串 | 数据发送时间，格式：2019-11-09 03:38:36 |
| 6 | index | 日志类别 | 数值 | 见附录 2 日志类别编码 |
| 7 | recorder | 模块名 | 字符串 | 模块名 ， 固定为”TAW” |
| 8 | version | 版本号 | 字符串 | 当前软件版本号 |

### 5.2.1 基本列

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_eid | 事件 ID | 字符串 |  |
| 2 | i_srcip | 源 IP 地址 | 字符串 | 支持IPv6 |
| 3 | i_dstip | 目的 IP地址 | 字符串 | 支持IPv6 |
| 4 | s_srcmac | 源MAC地址 | 字符串 |  |
| 5 | s_dstmac | 目的 MAC地址 | 字符串 |  |
| 6 | i_ipproto | 传输协议 | 数值 |  |
| 7 | i_srcport | 源端口 | 数值 |  |
| 8 | i_dstport | 目的端口 | 数值 |  |
| 9 | i_warninglevel | 告警级别 | 数值 | 附件3 告警级别编码表 |
| 10 | s_protocol | 应用协议 | 字符串 |  |
| 11 | s_protocolgroup | 应用协议分组 | 字符串 |  |
| 12 | s_devid | 设备 ID | 字符串 |  |
| 13 | i_logtime | 事件时间 | 数值 |  |
| 14 | i_rule_id | 告警规则ID | 数值 |  |
| 15 | s_remark | 告警描述 | 字符串 |  |
| 16 | i_sip_city_id | 源位置 | 数值 | TopIDA/T A-NET |
| 17 | i_dip_city_id | 目的位置 | 数值 | TopIDA/T A-NET |
| 18 | i_sip_score | 源 IP 信誉 | 数值 | TopIDA/T A-NET |
| 19 | i_dip_score | 目的 IP信誉 | 数值 | TopIDA/T A-NET |
| 20 | s_hostinfo_user | 实名用户名 | 字符串 | TopIDA/T A-NET |
| 21 | s_hostinfo_other | 实名用户信息 | 字符串 | TopIDA/T A-NET |

### 5.2.2 潜在危害

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 |  |
| 2 | s_alarm_type | 告警类型 | 字符串 |  |
| 3 | i_sound_light_alarm | 声光告警 | 数值 |  |
| 4 | s_db_user | 用户名 | 字符串 | TA-DB/TopDAP |
| 5 | s_db_table_optype_1 | SQL 操作类型 | 字符串 | TA-DB/TopDAP |
| 6 | s_db_retcode | 返回码 | 字符串 | TA-DB/TopDAP |
| 7 | s_db_name | 数据库名 | 字符串 | TA-DB/TopDAP |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.27.20.21" time="2022-06-23 20:03:28" index="503" recorder="TAW" version="V3.2294.4211.1_ias" s_eid="22062320032900000008" i_srcport="32295" i_dstport="20000" s_srcmac="02:1a:c5:01:00:00" s_dstmac="02:1a:c5:02:00:00" i_srcip="1.1.118.95" i_dstip="100.0.195.247" i_logtime="1655985808" s_protocol="DNP3" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efea0" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="3000001" s_remark="潜在危害分析告警：在1秒中捕获到1个事件[gk_1],事件ID:22062320032801018347" i_sip_city_id="335544320" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="dnp3_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="potenhazards_alarm" i_sound_light_alarm="1" s_db_user="systemdb" s_db_table_optype_1="select" s_db_retcode="0" s_db_name="aabb"
```

### 5.2.3 异常流量告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | TopIDA/T A-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | TopIDA/T A-NET |
| 3 | s_interface | 网口 | 字符串 | TopIDA/T A-NET |
| 4 | i_alarm_times | 告警次数 | 数值 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.27.20.21" time="2022-06-23 20:11:53" index="503" recorder="TAW" version="V3.2294.4211.1_ias" s_eid="22062320115301090743" i_srcport="27150" i_dstport="800" s_srcmac="02:1a:c5:01:00:00" s_dstmac="02:1a:c5:02:00:00" i_srcip="1.1.214.209" i_dstip="1.2.215.240" i_logtime="1655986313" s_protocol="" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efea0" i_ipproto="6" s_protocolgroup="" i_warninglevel="4" i_rule_id="600020" s_remark="Targa3攻击" i_sip_city_id="1633487911" i_dip_city_id="7899521612" i_sip_score="" i_dip_score="" s_hostinfo_user="user_aac" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="abnormal_flow" s_interface="" s_alarm_subtype="flood"
```

### 5.2.4 黑 URL 告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 3 | s_url | HTTP 访问URL | 字符串 | TA-NET |
| 4 | i_alarm_times | 告警次数 | 数值 | TA-NET |
| 5 | s_file_pcapname | 原始报文 | 字符串 | TA-NET |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="TopsecOS" dev_ip="10.7.68.180" time="2022-06-23 20:53:01" index="503" recorder="TAW" version="V3.2294.4864.1_net" s_eid="22062320532102004154" i_srcport="58068" i_dstport="80" s_srcmac="bc:e9:2f:a5:b2:99" s_dstmac="00:00:00:00:00:01" i_srcip="10.55.66.30" i_dstip="150.138.190.142" i_logtime="1655988781" s_protocol="HTTP" s_devid="c9c2da94-f768-11c0-bbd8-0d4869af8b" i_ipproto="6" s_protocolgroup="标准协议" i_warninglevel="0" i_rule_id="4000006" s_remark="URL告警信息: HTTP访问行为: GET" i_sip_city_id="" i_dip_city_id="169082889" i_sip_score="" i_dip_score="" s_hostinfo_user="http" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="black_rule" s_alarm_subtype="black_url" s_file_pcapname="" s_url="wework.qpic.cn/bizmail/UsjicJNC1TSf3vVlbRetjGb9xicydQZmhSgys7OVbe8ZEP9aJ0joapPw/0"
```

### 5.2.5 黑 IP 告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相 TA-NET |
| 3 | i_alarm_times | 告警次数 | 数值 | TA-NET |
| 4 | s_file_pcapname | 原始报文 | 字符串 | TA-NET |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="TopsecOS" dev_ip="10.7.68.180" time="2022-06-23 20:54:26" index="503" recorder="TAW" version="V3.2294.4864.1_net" s_eid="22062320542602042761" i_srcport="49499" i_dstport="80" s_srcmac="bc:e9:2f:a5:b2:99" s_dstmac="00:00:00:00:00:01" i_srcip="10.55.66.30" i_dstip="150.138.190.97" i_logtime="1655988866" s_protocol="HTTP" s_devid="c9c2da94-f768-11c0-bbd8-0d4869af8b" i_ipproto="6" s_protocolgroup="标准协议" i_warninglevel="0" i_rule_id="4000001" s_remark="ip告警信息: 命中源ip: 10.55.66.30 命中目的ip: 150.138.190.97" i_sip_city_id="" i_dip_city_id="169082889" i_sip_score="" i_dip_score="" s_hostinfo_user="http" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="black_rule" s_file_pcapname="22062320542603006645_1.pcap" s_alarm_subtype="black_ip"
```

### 5.2.6 黑域名告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 3 | s_domain | 域名信息 | 字符串 | TA-NET |
| 4 | i_alarm_times | 告警次数 | 数值 | TA-NET |
| 5 | s_file_pcapname | 原始报文 | 字符串 | TA-NET |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="TopsecOS" dev_ip="10.7.68.180" time="2022-06-23 20:56:38" index="503" recorder="TAW" version="V3.2294.4864.1_net" s_eid="22062320563802043351" i_srcport="51303" i_dstport="53" s_srcmac="52:56:ff:63:62:9b" s_dstmac="00:90:0b:2b:e1:af" i_srcip="10.7.67.44" i_dstip="8.8.8.8" i_logtime="1655988998" s_protocol="DNS" s_devid="c9c2da94-f768-11c0-bbd8-0d4869af8b" i_ipproto="17" s_protocolgroup="标准协议" i_warninglevel="2" i_rule_id="4000009" s_remark="域名告警信息: DNS域名: coco.miniast.com DNS数据包类型: DNS响应报文 查询IP: 194.195.223.249,139.177.196.162,139.59.109.18" i_sip_city_id="" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="black_rule" s_alarm_subtype="black_domain" s_file_pcapname="22062320563803006664_1.pcap" s_domain="coco.miniast.com"
```

### 5.2.7 黑账号告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 3 | s_account | 账号信息 | 字符串 | TA-NET |
| 4 | i_alarm_times | 告警次数 | 数值 | TA-NET |
| 5 | s_file_pcapname | 原始报文 | 字符串 | TA-NET |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="TopsecOS" dev_ip="172.19.9.179" time="2022-06-23 20:56:38" index="503" recorder="TAW" version="V3.2294.4864.1_net" s_eid="22062320563802043351" i_srcport="49722" i_dstport="80" s_srcmac="52:56:ff:63:62:9b" s_dstmac="00:90:0b:2b:e1:af" i_srcip="10.7.67.44" i_dstip="8.8.8.8" i_logtime="1655988998" s_protocol="新浪邮箱" s_devid="c9c2da94-f768-11c0-bbd8-0d4869af8b" i_ipproto="17" s_protocolgroup="标准协议" i_warninglevel="2" i_rule_id="4000009" s_remark="邮件告警信息: 发送者: yxltaw1@sina.com 接收者: yxltaw2@sina.com 主题: dddddddd" i_sip_city_id="687761257" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="xinlang_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="black_rule" s_alarm_subtype="black_account" s_file_pcapname="22062320563803006664_1.pcap" s_account="yxltaw1@sina.com"
```

### 5.2.8 敏感文件告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TA-NET |
| 3 | i_file_direct | 文件传输方向 | 数值 | (上传：1下载：2) TA-NET |
| 4 | s_file_context | 告警数据描述 | 字符串 | TA-NET |
| 5 | s_file_inpath | 实际告警文件内嵌路径 | 字符串 | TA-NET |
| 6 | s_file_filename | 传输文件名 | 字符串 | TA-NET |
| 7 | s_filename | 存储文件名 | 字符串 | TA-NET |
| 8 | i_alarm_times | 告警次数 | 数值 | TA-NET |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="Top" dev_ip="172.19.9.179" time="2020-05-07 20:45:35" index="503" recorder="TAW" version="V3.2294.3330.1_net" s_eid="15888563334625848360" i_srcport="50810" i_dstport="81" s_srcmac="00:00:00:00:00:00" s_dstmac="00:50:56:86:5a:1e" i_srcip="172.20.1.59" i_dstip="192.168.2.108" i_logtime="1588856333" i_ipproto="6" s_protocol="HTTP" s_protocolgroup="标准协议" i_warninglevel="0" s_devid="" i_rule_id="2" s_remark="{\"domain\": \"192.168.2.108:81\", \"protocol\": \"HTTP\", \"ret_code\": 200, \"url\": \"http://192.168.2.108:81/UpFileSubSys/BusinessFile/2017/6/13/201706130922/%E5%88%A4%E5%86%B3%E4%B9%A6/SmallFile/%E5%88%A4%E5%86%B3%E4%B9%A6_2.jpg?636329672258595609\", \"filetype\": \"jpg\", \"file_format\": \"\", \"server\": \"Microsoft-IIS/7.0\", \"checknum\": \"4aa5aa48cbc5c663f567a60358aaf39f\", \"cookie\": \"LoginCookie=systemId=3&userName=%e7%8e%8b%e6%9d%b0&password=&remPassword=on; ASP.NET_SessionId=yhlhf3jau1dew3i1w5tsqmja; USER_INFO=AC705F54A3F84B7072B71ADD758F1B702C8635880858F75AF260B33E27B71A66FFC3DE3A2F75F1D94B39F4CD88A1192BBE393A29159FF9DA6E0017F3839B3031783DDE2A19D1CC81FA27F078898601B34D82251C9A1DC05B488B385DE066EEBF8AD89712F86377013A66659056585882BC06AE083E5D1E8730B2E1940DA3FE8A48AC1DD3E08DEE82EB7084C03A4B78C22AB77FF265C7FE8DA3D8739E2BC6846DDC8EF85FC1401C76ED3492859AE20F3541D978DD35F9413E314CB9EE61D8C031E7E1A85598473CCE032C4F3F608232F44886D2F0862BB0E96D6E178065770BCE5023A31BD4CCD3A01485365B9D987FFD5353E6ED02EA80AF323BFBC87BCF7030FF73D7FE3188FF78762514BCB8580793; UserId=77; UserName=%e7%8e%8b%e6%9d%b0; isNeedKey=0\", \"user_agent\": \"Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 6.1; WOW64; Trident/4.0; SLCC2; .NET CLR 2.0.50727; .NET CLR 3.5.30729; .NET CLR 3.0.30729; .NET4.0C; .NET4.0E; HCTE; InfoPath.2)\", \"app_pro\": \"Http\", \"method\": \"GET\", \"refer\": \"http://192.168.2.108:81/Scanner/Index?QX=&OPERATION_ID=2858490&djbh=201706130922&SMQX=2&timestamp=1497341601048\"}" s_alarm_type="sensitive_file" s_alarm_subtype="picture_file" i_file_direct="2" s_file_context="" s_file_inpath="" s_file_filename="判决书_2.jpg" s_filename="20050720-1812113600-989926572_判决书_2.jpg" i_alarm_times="1"
```

#### 5.2.9.1 会话基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:33:19" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414331900037435" i_srcport="12705" i_dstport="102" s_srcmac="a0:8c:fd:d7:fb:a4" s_dstmac="10:60:4b:8d:e0:6e" i_srcip="192.168.102.63" i_dstip="192.168.102.14" i_logtime="1657780399" s_protocol="Siemens_S7" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="" i_warninglevel="0" i_rule_id="0" s_remark="工控设备连接告警信息: 当前流: 源ip:192.168.102.63 目的ip:192.168.102.14 未匹配所有会话基线" i_sip_city_id="671088640" i_dip_city_id="687761257" i_sip_score="" i_dip_score="" s_hostinfo_user="" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="decm_baseline" s_alarm_subtype="session_alarm"
```

#### 5.2.9.2 流量基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 4 | i_currentbps | 实时流速(kbps) | 数值 | TopIDA |
| 5 | i_currentpps | 实时包数 | 数值 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:32:22" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414322205050575" i_srcport="" i_dstport="34964" s_srcmac="" s_dstmac="02:1a:c5:02:00:00" i_srcip="" i_dstip="100.0.209.141" i_logtime="1657780342" s_protocol="Profinet" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="17" s_protocolgroup="" i_warninglevel="0" i_rule_id="17769" s_remark="工控设备流量告警信息: 超过流量基线上限 流量上限:0.03kb/s 流量下限:0.03kb/s" i_sip_city_id="687761257" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="base_line_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="decm_baseline" s_alarm_subtype="flow_alarm" i_currentbps="0.224219" i_currentpps="7"
```

##### 5.2.9.3.1 Modbus 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_modbus_func_code | 功能码 | 数值 | TopIDA |
| 4 | s_modbus_reg_val | 寄存器值 | 字符串 | TopIDA |
| 5 | s_modbus_coil_val | 线圈值 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:32:22" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414322200030977" i_srcport="2582" i_dstport="502" s_srcmac="00:0c:29:6b:2d:28" s_dstmac="00:c0:a8:f2:bf:fb" i_srcip="192.168.66.235" i_dstip="166.161.16.230" i_logtime="1657780342" s_protocol="Modbus" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="0" s_remark="Modbus告警: 所有基线均未匹配" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="base_line_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="modbus_alarm" i_modbus_func_code="42" s_modbus_reg_val="0,0,0,0" s_modbus_coil_val="0,1,0,0,0,0,0,1,0"
```

##### 5.2.9.3.2 DNP3 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_dnp3_link_sour | 源方站地址 | 数值 | TopIDA |
| 4 | i_dnp3_link_dest | 副方站地址 | 数值 | TopIDA |
| 5 | s_dnp3_app_object | 应用操作 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:31:53" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414315303031522" i_srcport="37136" i_dstport="20000" s_srcmac="02:1a:c5:01:00:00" s_dstmac="02:1a:c5:02:00:00" i_srcip="1.1.129.40" i_dstip="100.0.130.231" i_logtime="1657780313" s_protocol="DNP3" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="0" s_remark="DNP3告警: 所有基线均未匹配" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="dnp3_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="dnp3_alarm" i_dnp3_link_sour="9" i_dnp3_link_dest="100" s_dnp3_app_object="8532737,8520195,8527873"
```

##### 5.2.9.3.3 S7 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_s7comm_func | 功能码 | 数值 | TopIDA |
| 4 | i_s7comm_szl_id | 系统状态列表 | 数值 | TopIDA |
| 5 | s_s7comm_address | 地址 | 字符串 | TopIDA |
| 6 | s_s7comm_cla_pi_server | 程序调用服务 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:29:53" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414295300032854" i_srcport="1117" i_dstport="102" s_srcmac="00:0c:29:8a:1c:ce" s_dstmac="00:0c:29:dc:f3:8d" i_srcip="192.168.1.20" i_dstip="192.168.1.130" i_logtime="1657780193" s_protocol="Siemens_S7" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10008" s_remark="Siemens_S7告警: 地址异常 ;" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="s7_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="s7_alarm" i_s7comm_func="4" i_s7comm_szl_id="0" s_s7comm_address="1322050000d0,132702000500,1322050001e0,132211000000,132300000020,132300000000,132300000010,1325000000,1321230000b7,1321220000b7," s_s7comm_cla_pi_server="_DELE"
```

##### 5.2.9.3.4 IEC61850 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_mms_service_type | 服务类型 | 数值 | TopIDA |
| 4 | s_mms_objectName_domainId | 域 ID | 字符串 | TopIDA |
| 5 | s_mms_objectName_itemId | 项 ID | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:29:54" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414295400033215" i_srcport="50021" i_dstport="102" s_srcmac="10:e7:c6:32:4c:67" s_dstmac="00:10:f3:67:61:14" i_srcip="192.168.19.149" i_dstip="172.19.26.12" i_logtime="1657780194" s_protocol="IEC61850_MMS" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10137" s_remark="IEC61850_MMS告警:项ID异常;" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="mms_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="iec61850_alarm" i_mms_service_type="6" s_mms_objectName_domainId="PQSPQM1" s_mms_objectName_itemId="MMXU0$MX$VA"
```

##### 5.2.9.3.5 IEC104 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_iec104_asdu_causetx_req | 请求的传送原因 | 数值 | TopIDA |
| 4 | i_iec104_asdu_typeid_req | 请求的类型标识 | 数值 | TopIDA |
| 5 | s_iec104_asdu_causetx_res | 响应的传送原因 | 字符串 | TopIDA |
| 6 | s_iec104_asdu_typeid_res | 响应的类型标识 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:30:04" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414300404032972" i_srcport="12388" i_dstport="2404" s_srcmac="10:60:4b:6a:71:e9" s_dstmac="6c:3b:e5:0e:93:db" i_srcip="192.168.83.170" i_dstip="192.168.83.168" i_logtime="1657780204" s_protocol="IEC104" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10133" s_remark="IEC104告警: 响应的类型标识异常 ;" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="iec104_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="iec104_alarm" i_iec104_asdu_causetx_req="5" i_iec104_asdu_typeid_req="102" s_iec104_asdu_causetx_res="7" s_iec104_asdu_typeid_res="103"
```

##### 5.2.9.3.6 Profinet 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_pro_operation | 操作 | 数值 | TopIDA |
| 4 | s_pro_block_type | 块类型 | 字符串 | TopIDA |
| 5 | s_pro_addr | 地址 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:30:04" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414300402020704" i_srcport="49155" i_dstport="34964" s_srcmac="00:0e:8c:af:da:2c" s_dstmac="08:00:06:91:4f:c2" i_srcip="192.168.214.1" i_dstip="192.168.214.2" i_logtime="1657780204" s_protocol="Profinet" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="17" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10163" s_remark="Profinet告警: 块类型异常 ;" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="profinet_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="profinet_alarm" i_pro_operation="0" s_pro_block_type="0101,0102,0102,0104,0104,0104,0103" s_pro_addr="1,8000,8001,8002,8003,8004,10001,10002,20001,20002,20003,20002,20003,1,8000,8001,8002,8003,8004,20002,20003,10001,10002,20001,20002,20003,1,8000,8001,8002,8003,8004,10001,10002,20001,20002,20003"
```

##### 5.2.9.3.7 EthernetIP 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_cip_object | 控制命令码 | 数值 | TopIDA |
| 4 | i_cip_service | 控制值码 | 数值 | TopIDA |
| 5 | i_cip_attr_number | 控制点位序列号码 | 数值 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:29:53" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414295302004301" i_srcport="15548" i_dstport="44818" s_srcmac="00:50:56:8c:35:07" s_dstmac="00:50:56:8c:79:38" i_srcip="10.42.7.50" i_dstip="10.42.7.126" i_logtime="1657780193" s_protocol="EthernetIP" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10001" s_remark="EthernetIP告警: 控制值码异常 ;" i_sip_city_id="721420288" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="ethernetip_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="ethernetip_alarm" i_cip_object="2" i_cip_service="76" i_cip_attr_number="33"
```

##### 5.2.9.3.8 OPCDA 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_method_code | 方法ID | 数值 | TopIDA |
| 4 | s_interface_uuid | 接口UUID | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:32:49" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414324901076183" i_srcport="1125" i_dstport="19426" s_srcmac="00:0c:29:98:81:93" s_dstmac="00:0c:29:98:81:9d" i_srcip="13.10.10.12" i_dstip="13.10.20.7" i_logtime="1657780369" s_protocol="OPCDA" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10078" s_remark="OPCDA告警:方法名异常;接口名异常;" i_sip_city_id="671088640" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="opcda_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="opcda_alarm" i_method_code="0" s_interface_uuid="13486d50482111d2a4943cb306c10000"
```

##### 5.2.9.3.9 OPCUA 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_request_func | 请求功能码 | 数值 | TopIDA |
| 4 | i_response_func | 响应功能码 | 数值 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.22" time="2022-07-14 14:29:55" index="503" recorder="TAW" version="V3.2294.4227.80_ias" s_eid="22071414295503061627" i_srcport="1625" i_dstport="13314" s_srcmac="02:1a:c5:01:00:00" s_dstmac="02:1a:c5:02:00:00" i_srcip="1.1.72.106" i_dstip="100.0.253.39" i_logtime="1657780195" s_protocol="OPCUA" s_devid="c9c2da94-f768-11c0-bbd8-98e246d1a64" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10868" s_remark="OPCUA告警:请求功能码异常;响应功能码异常 ;" i_sip_city_id="335544320" i_dip_city_id="671088640" i_sip_score="" i_dip_score="" s_hostinfo_user="opcua_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="opcua_alarm" i_request_func="275" i_response_func="431"
```

##### 5.2.9.3.10 S7COMM_PLUS 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_func | 功能码 | 数值 | TopIDA |
| 4 | s_sessionid | 会话ID | 字符串 | TopIDA |
| 5 | i_protocol_version | 协议版本 | 数值 | TopIDA |
| 6 | s_cla_address | 请求访问地址 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-01 00:20:09" index="503" recorder="TAW" version="V3.2294.4325.1_ida" s_eid="22120100200901002471" i_srcport="54926" i_dstport="102" s_srcmac="e0:dc:a0:29:c6:e7" s_dstmac="e0:dc:a0:34:21:d4" i_srcip="192.168.1.5" i_dstip="192.168.1.3" i_logtime="1669825209" s_protocol="S7COMM_PLUS" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10001" s_remark="S7COMM_PLUS告警:会话id异常;" i_sip_city_id="335544320" i_dip_city_id="671088640" i_sip_score="0" i_dip_score="0" s_hostinfo_user="s7comm_plus_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="s7comm_plus_alarm" i_func="1356" s_sessionid="0x0000039b" i_protocol_version="3" s_cla_address="8395,8394"
```

##### 5.2.9.3.11 COAP 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | s_method_code | 请求方法 | 字符串 | TopIDA |
| 4 | s_uripath | 请求路径 | 字符串 | TopIDA |
| 5 | s_request_param | 请求参数 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-01 00:37:46" index="503" recorder="TAW" version="V3.2294.4325.1_ida" s_eid="22120100374601030238" i_srcport="5683" i_dstport="24286" s_srcmac="14:75:90:a6:9c:48" s_dstmac="f4:8e:38:aa:31:04" i_srcip="183.192.73.53" i_dstip="192.168.1.137" i_logtime="1669826266" s_protocol="CoAP" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" i_ipproto="17" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="0" s_remark="CoAP告警: 所有基线均未匹配 " i_sip_city_id="168951809" i_dip_city_id="671088640" i_sip_score="0" i_dip_score="0" s_hostinfo_user="coap_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="coap_alarm" s_method_code="0.04 DELETE" s_uripath="/myresource/storage" s_request_param="&a"
```

##### 5.2.9.3.12 OMRON_FINS 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_fins_service_id | 服务ID | 数值 | TopIDA |
| 4 | i_fins_command_code | 命令码 | 数值 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-01 00:38:39" index="503" recorder="TAW" version="V3.2294.4325.1_ida" s_eid="22120100383901030933" i_srcport="49171" i_dstport="9600" s_srcmac="00:0c:29:dd:6b:87" s_dstmac="00:00:0a:ba:de:9c" i_srcip="192.168.10.39" i_dstip="192.168.10.54" i_logtime="1669826319" s_protocol="Omron_fins" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" i_ipproto="6" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10120" s_remark="Omron_fins告警:服务id异常;命令码异常 ;" i_sip_city_id="671088640" i_dip_city_id="168951809" i_sip_score="0" i_dip_score="0" s_hostinfo_user="omron_fins_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="omron_fins_alarm" i_fins_service_id="27" i_fins_command_code="260"
```

##### 5.2.9.3.13 BACNET 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | i_npdu_net | 网络号 | 数值 | TopIDA |
| 4 | i_npdu_mac | 地址 | 数值 | TopIDA |
| 5 | s_bvlc_function | BVLC类型 | 字符串 | TopIDA |
| 6 | s_apdu_service | 服务 | 字符串 | TopIDA |
| 7 | s_npdu_type | NPDU类型 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-01 00:19:57" index="503" recorder="TAW" version="V3.2294.4325.1_ida" s_eid="22120100195700013959" i_srcport="47808" i_dstport="47808" s_srcmac="00:0c:29:34:a5:b9" s_dstmac="ff:ff:ff:ff:ff:ff" i_srcip="192.168.222.128" i_dstip="192.168.222.255" i_logtime="1669825197" s_protocol="BACNet" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" i_ipproto="17" s_protocolgroup="工控物联网" i_warninglevel="0" i_rule_id="10028" s_remark="BACNet告警: 服务异常 ;" i_sip_city_id="168951809" i_dip_city_id="671088640" i_sip_score="0" i_dip_score="0" s_hostinfo_user="bacnet_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="bacnet_alarm" i_npdu_net="26001" i_npdu_mac="114" s_bvlc_function="Original-Broadcast-NPDU" s_apdu_service="i-Am(0)" s_npdu_type="Who-Is-Router-To-Network"
```

##### 5.2.9.3.14 MELSEC 指令基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | i_alarm_times | 告警次数 | 数值 | TopIDA |
| 2 | s_alarm_type | 告警类型 | 字符串 | 根据附件 5 取相应字段的值 TopIDA |
| 3 | s_decm_command | 指令码 | 字符串 | TopIDA |
| 4 | s_plc_number | PLC编号 | 字符串 | TopIDA |

**示例：**

```text
vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-01 15:21:37" index="503" recorder="TAW" version="V3.2294.4325.1_ida" i_srcip="192.168.137.212" i_dstip="192.168.137.213" i_srcport="57201" i_dstport="5007" i_warninglevel="0" s_srcmac="00:0c:29:8d:dd:fd" s_dstmac="00:0c:29:51:39:38" i_ipproto="6" s_protocol="MELSEC" s_protocolgroup="工控物联网" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" s_eid="22120115213700017056" i_rule_id="10001" s_remark="MELSEC告警:指令码异常 ;PLC编号异常 ;" i_sip_city_id="671088640" i_dip_city_id="168951809" i_logtime="1669879297" i_sip_score="0" i_dip_score="0" s_hostinfo_user="melsec_user" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="melsec_alarm" s_decm_command="1829" s_plc_number="00ff"
```

#### 5.2.9.4 资产基线告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 | TopIDA |
| 2 | s_decmasset_protocol_name | 应用层协议名 | 字符串 | TopIDA |
| 3 | s_decmasset_dstmac | 设备 MAC | 字符串 | TopIDA |
| 4 | s_decmasset_vendor | 设备供应商 | 字符串 | TopIDA |
| 5 | s_decmasset_os | 设备操作系统 | 字符串 | TopIDA |

**示例：**

```text
i_srcip="null" i_dstip="5.2.14.183" i_srcport="0" i_dstport="42528" i_warninglevel="0" s_srcmac="null" s_dstmac="null" i_ipproto="17" s_protocol="Profinet" s_protocolgroup="" s_devid="c9c2da94-f768-11c0-bbd8-6457e5efd7e" s_eid="22120214095600094186" i_rule_id="0" s_remark="资产基线告警信息: 所有基线均未匹配" i_sip_city_id="671088640" i_dip_city_id="168951809" i_logtime="1669961396" i_sip_score="0" i_dip_score="0" s_hostinfo_user="decmasset_user" s_hostinfo_other="" vendor="Topsec" dev_type="16" dev_name="TopsecOS" dev_ip="10.26.168.26" time="2022-12-02 14:09:56" index="503" recorder="TAW" version="V3.2294.4325.1_ida" s_alarm_type="decmasset_alarm" s_decmasset_protocol_name="Profinet" s_decmasset_dstmac="00:0c:29:e7:5d:67" s_decmasset_vendor="VMware Inc." s_decmasset_os=""
```

# 6 安全日志

- 原表名 / log_type 标识：`topas_audit_security_log`
- 日志中文名：安全日志
- index：`503`；recorder：`TAW`
- 日志类别（业务初判）：告警日志

## 6.1 公共部分

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商标识 | 字符串 | 唯一标识厂商，固定为（天融信\|Topsec） |
| 2 | dev_type | 设备类型 | 数值 | 见附录 1 设备类型编码表 |
| 3 | dev_name | 设备名称 | 字符串 | 唯一标识设备，已注册系统使用PSN码，未注册系统使用默认设备名称（TopsecOS） |
| 4 | dev_ip | 管理地址 | 字符串 | 设备 IP，支持ipv6 |
| 5 | time | 数据发送时间 | 字符串 | 数据发送时间，格式：2019-11-09 03:38:36 |
| 6 | index | 日志类别 | 数值 | 见附录 2 日志类别编码 |
| 7 | recorder | 模块名 | 字符串 | 模块名 ， 固定为”TAW” |
| 8 | version | 版本号 | 字符串 | 当前软件版本号 |

## 6.2 基本列

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_eid | 事件 ID | 字符串 |  |
| 2 | i_srcip | 源 IP 地址 | 字符串 | 支持IPv6 |
| 3 | i_dstip | 目的 IP地址 | 字符串 | 支持IPv6 |
| 4 | s_srcmac | 源MAC地址 | 字符串 |  |
| 5 | s_dstmac | 目的 MAC地址 | 字符串 |  |
| 6 | i_ipproto | 传输协议 | 数值 |  |
| 7 | i_srcport | 源端口 | 数值 |  |
| 8 | i_dstport | 目的端口 | 数值 |  |
| 9 | i_warninglevel | 风险级别 | 数值 | 附件3 告警级别编码表 |
| 10 | s_protocol | 应用协议 | 字符串 |  |
| 11 | s_protocolgroup | 应用协议分组 | 字符串 |  |
| 12 | s_devid | 设备 ID | 字符串 |  |
| 13 | i_logtime | 事件时间 | 数值 |  |
| 14 | i_rule_id | 告警规则ID | 数值 |  |
| 15 | s_remark | 告警描述 | 字符串 |  |
| 16 | i_sip_city_id | 源位置 | 数值 | TopIDA/T A-NET |
| 17 | i_dip_city_id | 目的位置 | 数值 | TopIDA/T A-NET |
| 18 | i_sip_score | 源 IP 信誉 | 数值 | TopIDA/T A-NET |
| 19 | i_dip_score | 目的 IP信誉 | 数值 | TopIDA/T A-NET |
| 20 | s_hostinfo_user | 实用用户名 | 字符串 | TopIDA/T A-NET |
| 21 | s_hostinfo_other | 实用用户信息 | 字符串 | TopIDA/T A-NET |

## 6.3 网络攻击告警

| 序号 | 关键字 | 名称 | 值类型 | 说明/适用对象 |
| --- | --- | --- | --- | --- |
| 1 | s_alarm_type | 告警类型 | 字符串 |  |
| 2 | s_alarm_subtype | 告警子类型 | 字符串 | 根据附件 5 取相应字段的值 |
| 3 | s_trojan_name | 木马名称 | 字符串 | 根据附件 5 取相应字段的值 |
| 4 | s_attack_type | 攻击类型 | 字符串 |  |
| 5 | s_cve | CVE | 字符串 |  |
| 6 | i_alarm_times | 告警次数 | 数值 |  |
| 7 | s_ips_os | 操作系统 | 字符串 |  |
| 8 | s_affected_service | 受影响的业务 | 字符串 |  |
| 9 | s_police_attack | 公安类型 | 字符串 |  |
| 10 | s_pop | 流行程度 | 字符串 |  |
| 11 | i_linkage | 设备联动 | 数值 |  |
| 12 | s_application | 应用名称 | 字符串 |  |
| 13 | s_file_pcapname | 原始报文 | 字符串 |  |
| 14 | i_sound_light_alarm | 声光报警 | 数值 |  |

**示例：**

```text
vendor="Topsec" dev_type="6" dev_name="TopsecOS" dev_ip="10.7.68.180" time="2022-06-23 17:27:00" index="503" recorder="TAW" version="V3.2294.4864.1_net" s_eid="22062317270103005556" i_srcport="65304" i_dstport="445" s_srcmac="52:56:ff:97:96:d5" s_dstmac="00:90:0b:2b:e1:af" i_srcip="10.7.67.71" i_dstip="10.7.76.208" i_logtime="1655976420" s_protocol="SMB" s_devid="c9c2da94-f768-11c0-bbd8-0d4869af8b" i_ipproto="6" s_protocolgroup="标准协议" i_warninglevel="8" i_rule_id="24772" s_remark="勒索软件-Microsoft Windows SMB 渗透攻击(MS17-010)" i_sip_city_id="" i_dip_city_id="" i_sip_score="" i_dip_score="" s_hostinfo_user="leisuoceshi@168.com" s_hostinfo_other="" i_alarm_times="1" s_alarm_type="attack" s_alarm_subtype="代码执行" s_trojan_name="勒索软件-Microsoft Windows SMB 渗透攻击(MS17-010)" s_attack_type="其他" s_cve="2017-0143" s_ips_os="Windows" s_affected_service="文件传输" s_police_attack="恶意软件" s_pop="中" i_linkage="0" s_application="SMB" s_file_pcapname="" i_sound_light_alarm="1"
```

## 源提取说明

- 字段表通过 `pdfplumber.find_tables()` / `extract_tables()` 从源 PDF 第 58–77 页提取，跨页表格按关键字去重合并。
- 单元格内换行按 CJK/英文词边界规则合并；`说明` 与 `适用对象` 合并为 `说明/适用对象` 列。
- 原始日志样例摘自各子章节示例，长样例（敏感文件 JSON 描述等）保留完整文本。
- 第 3/4 章审计日志、系统日志及附录编码表仅作为字段枚举参考，未单独列为日志类型。
