# 天融信 TopIDP 原始日志说明

来源文档：`1-doc/TopIDP 输出信息格式规范 v3-发布版.pdf`（TopIDP 设备输出格式规范 V3.2294.2074m.1_ips）。
传输：Syslog（UDP/TCP）；格式：WELF（WebTrends Enhanced Log File Format），UTF-8 编码；字段为 `key="value"` 空格分隔。

## 拟生成日志类型清单

> 按文档 broad 章节 `3.4 安全威胁日志`、`3.5 流量审计日志` 归类；管理日志（3.2）、系统日志（3.3）及附录编码表不单独拆为日志类型目录。

| broad 章节 | 原表名 | 日志中文名 | 文档章节 | index | recorder | 日志类别（业务初判） |
| --- | --- | --- | --- | --- | --- | --- |
| 3.4 安全威胁日志 | `topas_ips_attack` | 攻击检测日志 | 3.4.3 攻击检测日志 | 301 | attack | 告警日志 |
| 3.4 安全威胁日志 | `topas_ips_virus` | 恶意软件日志 | 3.4.4 恶意软件日志 | 302 | virus | 告警日志 |
| 3.5 流量审计日志 | `topas_ips_audit_file` | 文件审计日志 | 3.5.6 文件审计 | 404 | audit_file | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_ftp` | FTP审计日志 | 3.5.8 FTP审计 | 405 | audit_ftp | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_nfs` | NFS审计日志 | 3.5.10 NFS审计 | 412 | audit_nfs | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_smb` | SMB审计日志 | 3.5.11 SMB审计 | 413 | audit_smb | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_ldap` | LDAP审计日志 | 3.5.13 LDAP审计 | 416 | audit_ldap | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_rdp` | RDP审计日志 | 3.5.14 RDP审计 | 417 | audit_rdp | 流量日志 |
| 3.5 流量审计日志 | `topas_ips_audit_db` | 数据库审计日志 | 3.5.15 数据库审计 | 418 | audit_db | 流量日志 |

## 公共格式说明

- 每条日志由多个 `key="value"` 结构组成，字段顺序须与文档一致，字段间以单个空格分隔。
- 字符串 value 含引号时使用 `\"` 转义，含反斜杠时使用 `\\` 转义；空 value 写为 `key=""`。
- UDP 单条日志最大 1400 字节（按字段截断）；TCP 最大 10000 字节，支持加密传输。
- 安全威胁日志 = 公共部分（3.4.1）+ 安全威胁公共部分（3.4.2）+ 功能部分；流量审计日志 = 公共部分（3.5.1）+ 流量审计公共部分（3.5.2）+ 功能部分。
- 枚举参考：`dev_type` 见附录 3.1 设备类型编码表；`index` 见附录 3.2 日志类别编码表；`proto` 见附录 3.3；`op` 见附录 3.4；`app_pro` 见附录 3.5；攻击/恶意软件 `type`/`sub_type` 分别见附录攻击事件分类表、恶意软件分类表。

## 攻击检测日志

- 原表名 / log_type 标识：`topas_ips_attack`
- 日志中文名：攻击检测日志
- 文档章节：3.4.3 攻击检测日志（所属 broad 章节：3.4 安全威胁日志）
- index：`301`；recorder：`attack`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
vendor="topsec" dev_type="1" dev_name="TopsecOS" dev_ip="192.168.113.101" time="2020-06-11 02:27:07" index="301" recorder="attack" type="17" sub_type="" level="1" sid="427299216830932575" proto="2" sip="10.10.10.1" sport="53490" dip="10.10.10.2" dport="80" sipv6="" dipv6="" vid="" sdev="feth1" ddev="" smac="00:00:00:00:00:01" dmac="00:00:00:00:00:02" op="1" rule="95000" msg="22222" repeat="1" cve="" app_pro="1" app="HTTP" method="POST" appendix="(URL=http://www.example.com/admbook/write.php)" response_code="200 OK" file="" client="unknown,sun-tzu" server="unknown" sgeo="Private IP" dgeo="Private IP" result="0" x_forwarded_for="GUESS_WHAT:';if(isset($_GET[CMD])){ECHO'Hi .Master!';INI_SET('max_execution_time',0);PASSTHRU($_GET[CMD]);DIE;}echo'" x_real_ip="1::111" direction="c2s" fingerprint="2,474554#" req_header="UE9TVCAvYWRtYm9vay93cml0ZS5waHAgSFRUUC8xLjENClJlZmVyZXI6IGh0dHA6Ly93d3cuc3RvbmVkY29kZXIub3JnL2FkbWJvb2svaW5kZXgucGhwDQpYLUZvcndhcmRlZC1Gb3I6IEdVRVNTX1dIQVQ6JztpZiAoaXNzZXQoJF9HRVRbQ01EXSkpe0VDSE8nSGkgLk1hc3RlciEnO0lOSV9TRVQoJ21heF9leGVjdXRpb25fdGltZScsMCk7UEFTU1RIUlUoJF9HRVRbQ01EXSk7RElFO31lY2hvJw0KQ29udGVudC1UeXBlOiBhcHBsaWNhdGlv" req_body="cGFnZT0xJm5hbWU9d2hvYW1pJnVybD0mZW1haWw9d2hvYW1pQFNVTlRaVS5DT00maWNxPSZtZXNzYWdlPUklMjBsb3ZlJTIwaXRhbGlhbiUyMGd1eXNl" resp_header="SFRUUC8xLjEgMjAwIE9LDQpTZXJ2ZXI6IEFwYWNoZQ0KTGFzdC1Nb2RpZmllZDogTW9uLCAwMiBGZWIgMjAwNCAxMTozMjo0MSBHTVQNCkVUYWc6ICJhODQo=" resp_body="UHduVCE="
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | type | 分类 | 数值 | 是 |
| 9 | sub_type | 子分类 | 数值 | 否 |
| 10 | level | 风险等级 | 数字 | 是 |
| 11 | sid | 会话ID | 数值 | 是 |
| 12 | proto | 网络层协议 | 数值 | 是 |
| 13 | sip | 源地址 | 字符串 | 是 |
| 14 | sport | 源端口 | 数值 | 是 |
| 15 | dip | 目的地址 | 字符串 | 是 |
| 16 | dport | 目的端口 | 数值 | 是 |
| 17 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 18 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 19 | vid | VLANid | 字符串 | 否 |
| 20 | sdev | 入接口 | 字符串 | 否 |
| 21 | ddev | 出接口 | 字符串 | 否 |
| 22 | smac | 源物理地址 | 字符串 | 否 |
| 23 | dmac | 目的物理地址 | 字符串 | 否 |
| 24 | op | 动作 | 数值 | 是 |
| 25 | rule | 规则id或事件ID | 数值 | 否 |
| 26 | msg | 规则名或事件描述 | 字符串 | 是 |
| 27 | repeat | 次数 | 数值 | 是 |
| 28 | cve | CVE编号 | 字符串 | 否 |
| 29 | app_pro | 应用层协议 | 数值 | 是 |
| 30 | app | 应用 | 字符串 | 是 |
| 31 | method | 协议命令 | 字符串 | 否 |
| 32 | appendix | 附加信息 | 字符串 | 否 |
| 33 | response_code | 响应码 | 字符串 | 否 |
| 34 | file | 取证报文文件名 | 字符串 | 否 |
| 35 | client | 客户端信息 | 字符串 | 否 |
| 36 | server | 服务器信息 | 字符串 | 否 |
| 37 | sgeo | 源地理信息 | 字符串 | 否 |
| 38 | dgeo | 目的地址信息 | 字符串 | 否 |
| 39 | result | 判定结果 | 数值 | 是 |
| 40 | x_forwarded_for | http对应头域值 | 字符串 | 否 |
| 41 | x_real_ip | http对应头域值 | 字符串 | 否 |
| 42 | direction | 攻击方向 | 字符串 | 否 |
| 43 | fingerprint | 攻击指纹 | 字符串 | 否 |
| 44 | req_header | 请求头 | 字符串 | 否 |
| 45 | req_body | 请求体 | 字符串 | 否 |
| 46 | resp_header | 响应头 | 字符串 | 否 |
| 47 | resp_body | 响应体 | 字符串 | 否 |

> 字段行数：47。

## 恶意软件日志

- 原表名 / log_type 标识：`topas_ips_virus`
- 日志中文名：恶意软件日志
- 文档章节：3.4.4 恶意软件日志（所属 broad 章节：3.4 安全威胁日志）
- index：`302`；recorder：`virus`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
vendor="topsec" dev_type="4" dev_name="" dev_ip="192.168.23.50" time="2019-09-24 17:44:23" index="302" recorder="virus" type="11" sub_type="11.1" level="4" sid="5d89e577000015f" proto="TCP" sip="18.1.1.2" sport="20" dip="17.1.1.2" dport="49946" sipv6="" dipv6="" vid="" sdev="feth0" ddev="feth1" smac="00:0C:29:4D:04:B8" dmac="00:90:0B:3E:C0:DA" op="alert" rule="0" msg="13296f528d570e126b7671639f215745" repeat="1" file="code哼red2.exe" filetype="EXE" filesize="8192" md5="13296f528d570e126b7671639f21574" sha1="" app_pro="FTP" app="FTP" method="STOR" appendix="" direction="c2s" sgeo="美国" dgeo="美国"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | type | 分类 | 数值 | 是 |
| 9 | sub_type | 子分类 | 数值 | 否 |
| 10 | level | 风险等级 | 数字 | 是 |
| 11 | sid | 会话ID | 数值 | 是 |
| 12 | proto | 网络层协议 | 数值 | 是 |
| 13 | sip | 源地址 | 字符串 | 是 |
| 14 | sport | 源端口 | 数值 | 是 |
| 15 | dip | 目的地址 | 字符串 | 是 |
| 16 | dport | 目的端口 | 数值 | 是 |
| 17 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 18 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 19 | vid | VLANid | 字符串 | 否 |
| 20 | sdev | 入接口 | 字符串 | 否 |
| 21 | ddev | 出接口 | 字符串 | 否 |
| 22 | smac | 源物理地址 | 字符串 | 否 |
| 23 | dmac | 目的物理地址 | 字符串 | 否 |
| 24 | op | 动作 | 数值 | 是 |
| 25 | rule | 规则id | 数值 | 是 |
| 26 | msg | 规则名/事件描述 | 字符串 | 是 |
| 27 | repeat | 次数 | 数值 | 是 |
| 28 | file | 文件名 | 字符串 | 是 |
| 29 | filetype | 文件类型 | 字符串 | 是 |
| 30 | filesize | 文件大小 | 数值 | 是 |
| 31 | md5 | 文件MD5 | 字符串 | 是 |
| 32 | sha1 | 文件SHA1 | 字符串 | 否 |
| 33 | app_pro | 应用层协议 | 数值 | 是 |
| 34 | app | 应用 | 字符串 | 是 |
| 35 | method | 协议命令 | 字符串 | 否 |
| 36 | appendix | 附加信息 | 字符串 | 否 |
| 37 | direction | 攻击方向 | 字符串 | 否 |
| 38 | sgeo | 源地理信息 | 字符串 | 否 |
| 39 | dgeo | 目的地址信息 | 字符串 | 否 |

> 字段行数：39。

## 文件审计日志

- 原表名 / log_type 标识：`topas_ips_audit_file`
- 日志中文名：文件审计日志
- 文档章节：3.5.6 文件审计（所属 broad 章节：3.5 流量审计日志）
- index：`404`；recorder：`audit_file`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="4" dev_name="" dev_ip="192.168.113.101" time="2019-09-18 11:32:08" index="404" recorder="audit_file" sid="5d81a5380026851" proto="2" sip="12.1.1.2" sport="54454" dip="12.1.1.100" dport="54656" sipv6="" dipv6="" vid="" sdev="feth0" ddev="" smac="00:0C:29:05:1C:67" dmac="00:0C:29:DC:86:60" application="FTP" file="04--csrss.exe" filesize="104470784514048" filetype="EXE" md5="342271f6142e7c70805b8a81e1ba5f5c" direction="s2c"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | application | 应用层协议 | 字符串 | 是 |
| 22 | file | 原始文件名 | 字符串 | 是 |
| 23 | filesize | 还原文件大小 | 数值 | 是 |
| 24 | filetype | 文件类型 | 字符串 | 是 |
| 25 | md5 | 还原文件的md5 | 字符串 | 是 |
| 26 | direction | 文件传输方向 | 字符串 | 是 |

> 字段行数：26。

## FTP审计日志

- 原表名 / log_type 标识：`topas_ips_audit_ftp`
- 日志中文名：FTP审计日志
- 文档章节：3.5.8 FTP审计（所属 broad 章节：3.5 流量审计日志）
- index：`405`；recorder：`audit_ftp`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="4" dev_name="" dev_ip="192.168.113.101" time="2019-09-18 11:32:08" index="405" recorder="audit_ftp" sid="5d81a5380026850" proto="2" sip="12.1.1.100" sport="54588" dip="12.1.1.2" dport="21" sipv6="" dipv6="" vid="" sdev="feth0" ddev="" smac="00:0C:29:DC:86:60" dmac="00:0C:29:05:1C:67" user="anonymous" cmd="RETR" ret="Transfer complete" ret_code="226" file="04--csrss.exe"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | user | 登陆名 | 字符串 | 否 |
| 22 | cmd | 命令 | 字符串 | 是 |
| 23 | ret | 操作结果 | 字符串 | 否 |
| 24 | ret_code | 返回状态码 | 字符串 | 否 |
| 25 | file | 附件名称 | 字符串 | 否 |

> 字段行数：25。

## NFS审计日志

- 原表名 / log_type 标识：`topas_ips_audit_nfs`
- 日志中文名：NFS审计日志
- 文档章节：3.5.10 NFS审计（所属 broad 章节：3.5 流量审计日志）
- index：`412`；recorder：`audit_nfs`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="4" dev_name="" dev_ip="192.168.113.101" time="2019-09-18 11:38:50" index="412" recorder="audit_nfs" sid="5d81a6ca0026855" proto="2" sip="192.168.113.5" sport="781" dip="192.168.113.3" dport="2049" sipv6="" dipv6="" vid="" sdev="feth0" ddev="" smac="00:0C:29:05:DF:E8" dmac="00:0C:29:20:09:CE" nfs_version="0" operation="1" result="0" nfs_proc="compound" nfs_op="read" file_name="SecureCRTPortable.exe" file_size="68836" deal_size="68836"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | nfs_version | nfs版本号 | 数值 | 是 |
| 22 | operation | 操作 | 数值 | 是 |
| 23 | result | 操作结果 | 数值 | 是 |
| 24 | nfs_proc | nfs过程 | 字符串 | 是 |
| 25 | nfs_op | nfsoperation | 字符串 | 否 |
| 26 | file_name | 文件名 | 字符串 | 否 |
| 27 | file_size | 文件长度 | 数值 | 否 |
| 28 | deal_size | 实际处理长度 | 数值 | 否 |

> 字段行数：28。

## SMB审计日志

- 原表名 / log_type 标识：`topas_ips_audit_smb`
- 日志中文名：SMB审计日志
- 文档章节：3.5.11 SMB审计（所属 broad 章节：3.5 流量审计日志）
- index：`413`；recorder：`audit_smb`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="4" dev_name="" dev_ip="192.168.113.101" time="2019-09-18 11:51:39" index="413" recorder="audit_smb" sid="5d81a9cb0000001" proto="2" sip="192.168.23.158" sport="51247" dip="192.168.23.69" dport="445" sipv6="" dipv6="" vid="" sdev="feth0" ddev="" smac="10:60:4B:6A:71:D7" dmac="64:51:06:5A:55:91" smb_version="2" operation="0" result="0" smb_cmd="write" user_name="topsec" host_name="10232-SSG" session_id="4398046511149" tree_id="9" file_name="CVE__2013-4123__CVE 2013-4123 __1.1.181.233.pcap" file_size="3691" deal_size="3691"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | smb_version | smb版本号 | 数值 | 是 |
| 22 | operation | 操作 | 数值 | 是 |
| 23 | result | 操作结果 | 数值 | 是 |
| 24 | smb_cmd | Smb命令 | 字符串 | 是 |
| 25 | user_name | 用户名 | 字符串 | 否 |
| 26 | host_name | 客户端主机名 | 字符串 | 否 |
| 27 | session_id | 会话id | 数值 | 是 |
| 28 | tree_id | treeconnectionid | 数值 | 是 |
| 29 | file_name | 文件名 | 字符串 | 否 |
| 30 | file_size | 文件长度 | 数值 | 否 |
| 31 | deal_size | 实际处理长度 | 数值 | 否 |

> 字段行数：31。

## LDAP审计日志

- 原表名 / log_type 标识：`topas_ips_audit_ldap`
- 日志中文名：LDAP审计日志
- 文档章节：3.5.13 LDAP审计（所属 broad 章节：3.5 流量审计日志）
- index：`416`；recorder：`audit_ldap`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="1" dev_name="TopsecOS" dev_ip="192.168.204.111" time="2020-01-10 07:54:20" index="416" recorder="audit_ldap" sid="423755985044111606" proto="2" sip="181.1.1.1" sport="36587" dip="181.1.1.2" dport="389" sipv6="" dipv6="" vid="" sdev="feth1" ddev="" smac="28:51:32:10:5E:A9" dmac="00:0C:29:C1:EF:19" username="user1" password="wky_send123456789wky_send123456" version="3"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | username | 用户名 | 字符串 | 否 |
| 22 | password | 用户密码 | 字符串 | 否 |
| 23 | version | 协议版本 | 字符串 | 是 |

> 字段行数：23。

## RDP审计日志

- 原表名 / log_type 标识：`topas_ips_audit_rdp`
- 日志中文名：RDP审计日志
- 文档章节：3.5.14 RDP审计（所属 broad 章节：3.5 流量审计日志）
- index：`417`；recorder：`audit_rdp`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="1" dev_name="TopsecOS" dev_ip="192.168.204.111" time="2020-01-10 07:53:45" index="417" recorder="audit_rdp" sid="423755975380435122" proto="2" sip="192.168.41.1" sport="47410" dip="192.168.41.146" dport="3389" sipv6="" dipv6="" vid="" sdev="feth1" ddev="" smac="00:50:56:C0:00:08" dmac="00:0C:29:25:F9:34" username="liuludan" password="123456"
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | username | 用户名 | 字符串 | 否 |
| 22 | password | 用户密码 | 字符串 | 否 |

> 字段行数：22。

## 数据库审计日志

- 原表名 / log_type 标识：`topas_ips_audit_db`
- 日志中文名：数据库审计日志
- 文档章节：3.5.15 数据库审计（所属 broad 章节：3.5 流量审计日志）
- index：`418`；recorder：`audit_db`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
vendor="topsec" dev_type="1" dev_name="TopsecOS" dev_ip="192.168.11.240" time="2020-08-26 14:08:58" index="418" recorder="audit_db" sid="429073175226089477" proto="2" sip="12.1.1.117" sport="49686" dip="12.1.1.120" dport="50000" sipv6="" dipv6="" vid="" sdev="feth1" ddev="" smac="00:0C:29:49:55:E5" dmac="00:50:56:9B:18:B3" dbtype="db2" version="SQL11011" username="db2admin" password="iTZ9n9IW/b08tdYxrtHwXw==" dbname="SAMPLE" command="select current schema from sysibm.sysdummy1 " retcode="NP01F" retmsg=""
```

### 源字段定义

> 列与源 PDF 字段表一致：`序号` / `关键字` / `字段名称` / `值类型` / `必填`。

| 序号 | 关键字 | 字段名称 | 值类型 | 必填 |
| --- | --- | --- | --- | --- |
| 1 | vendor | 厂商ID | 字符串 | 是 |
| 2 | dev_type | 设备类型 | 数值 | 是 |
| 3 | dev_name | 设备名称 | 字符串 | 是 |
| 4 | dev_ip | 管理地址 | 字符串 | 是 |
| 5 | time | 时间 | 字符串 | 是 |
| 6 | index | 日志类别 | 数值 | 是 |
| 7 | recorder | 模块名 | 字符串 | 是 |
| 8 | sid | 会话ID | 数值 | 是 |
| 9 | proto | 网络层协议 | 数值 | 是 |
| 10 | sip | 源地址 | 字符串 | 是 |
| 11 | sport | 源端口 | 数值 | 是 |
| 12 | dip | 目的地址 | 字符串 | 是 |
| 13 | dport | 目的端口 | 数值 | 是 |
| 14 | sipv6 | 源IPv6地址 | 字符串 | 否 |
| 15 | dipv6 | 目的IPv6地址 | 字符串 | 否 |
| 16 | vid | VLANid | 字符串 | 否 |
| 17 | sdev | 入接口 | 字符串 | 否 |
| 18 | ddev | 出接口 | 字符串 | 否 |
| 19 | smac | 源物理地址 | 字符串 | 是 |
| 20 | dmac | 目的物理地址 | 字符串 | 是 |
| 21 | dbtype | 数据库类型 | 字符串 | 是 |
| 22 | version | 版本号 | 字符串 | 否 |
| 23 | username | 用户名 | 字符串 | 否 |
| 24 | password | 用户密码 | 字符串 | 否 |
| 25 | dbname | 数据库名称 | 字符串 | 否 |
| 26 | command | SQL | 字符串 | 否 |
| 27 | retcode | 响应码 | 字符串 | 否 |
| 28 | retmsg | 返回消息 | 字符串 | 否 |

> 字段行数：28。

## 源提取说明

- 字段表通过 `pdfplumber.find_tables()` / `extract_tables()` 从源 PDF 提取，跨页表格按序号合并。
- 原始日志样例摘自附录 4.1 / 4.2，长样例（攻击检测 req/resp 头体等）保留完整文本。
- 附录 3.1–3.5 编码表及攻击/恶意软件分类表仅作为字段枚举参考，未单独列为日志类型。
