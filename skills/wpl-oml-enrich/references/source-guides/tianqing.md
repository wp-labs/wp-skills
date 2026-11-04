# 奇安信天擎终端安全管理系统 Syslog 接口说明和字典表

来源文档：`1-doc/奇安信天擎终端安全管理系统V10.0R7-Syslog接口说明和字典表V1.18(250908).pdf`

> 由源 PDF 整理。字段定义使用 PDF 原生表格整理为 Markdown 表格（`字段标记` / `类型` / `说明` / `输出示例`，或 `字段名称` / `字段解释`）；日志样例按 JSON 记录边界重新拼接，PDF 分页和版面换行不作为记录结束标志。跨页字段表会自动合并。不筛选日志类型，不改写字段语义。

完全公开
Syslog 接口说明和字典
表
创建时间：2022 年3月18 日
修改时间：2025 年9月8 日2025 年9 月8日
网络安全服务热线：95015
公司网址：https://www.qianxin.com/
联系地址：北京市西城区西直门外南路 26 号院1 号楼
邮编：100044


 版权声明
奇安信集团，保留所有权利。
奇安信集团及其关联公司对其发行的或与合作伙伴共同发行的产品享有版权，本文中出现的
任何文字叙述、文档格式、插图、照片、方法、过程描述等内容，除另有特别注明外，所有
版权均属奇安信集团及其关联公司所有；受各国版权法及国际版权公约的保护。
对于上述版权内容，任何个人、机构未经奇安信集团或其关联公司的书面授权许可，不得以
任何方式复制或引用本文的任何片断；超越合理使用范畴、并未经上述公司书面许可的使用
行为，奇安信集团或其关联公司均保留追究法律责任的权利。
由于产品版本升级或其它原因，本手册内容会不定期进行更新。除非另有约定，本手册仅作
为使用指导，本手册中的所有陈述、信息和建议不构成任何明示或暗示的担保。


 免责声明
本免责声明（“本声明”）适用于奇安信集团（包括但不限于奇安信科技集团股
份有限公司、奇安信网神信息技术（北京）股份有限公司、北京网康科技有限
公司，以及前述主体直接或者间接控制的法律实体）旗下推出的全部产品和/或
服务（以下统称“本产品”）。如您使用前述产品，即表示您同意接受本声明的
一切内容。如果您不同意接受，请立即停止使用相关产品。
奇安信集团有权随时自行决定修改、添加或删除本声明的全部或部分内容。您
有责任定期检查免责声明部分的内容，以了解是否发生了变更。如您在我们发
布变更后继续使用本产品，即表示您接受并同意这些变更。
1. 您明确理解并同意，本产品按“现状”提供，不存在任何形式的明示或暗示
保证，并且在适用法律允许的最大范围内，奇安信集团不提供任何明示
或暗示的陈述或保证，包括但不限于有关适销性、适用于特定目的以及
不侵犯第三方权利的保证。奇安信集团不保证产品中所含的功能将满足
您的全部要求，也不保证您对本产品的使用不会中断或出错。选择本产
品来达到预期结果，以及安装、使用本产品并获取结果所带来的所有责
任和风险由您承担。
2. 奇安信集团承诺致力于不断提升产品的质量，本产品是在现有技术水平基础
上提供的，但奇安信集团无法保证您使用本产品将完全符合您的期望，包括
但不限于不能保证您【通过使用产品能够发现所有的安全漏洞以及能检测到
所有的入侵威胁，检测到的入侵威胁不保证完全正确】，您理解并同意，出
现前述不符合您对产品期望的情形不视为奇安信集团违约。
3. 您明确理解并同意，您在使用本产品过程中可能发生不可抗力或不可预见的
情形，包括但不限于：1)被某些未经许可的个人、团体或机构通过某种渠道
获得或篡改；2)因通信繁忙出现延迟，或因其他原因出现中断、停顿或数据
不完全、数据错误等情况，从而使交易出现错误、延迟、中断或停顿；3)因
地震、火灾、台风及其他各种不可抗力因素引起的停电、网络系统故障、电
脑故障等；4)计算机系统可能因存在性能缺陷、质量问题、计算机病毒、硬
件故障及其他原因；黑客攻击、计算机病毒侵入或发作等非可归责于奇安信
集团的原因；5）政府管制、网络故障、国家政策变化、法律法规之变化等。
如发生不可抗力或不可预见的情形，奇安信集团将尽最大努力予以补救，但
奇安信集团对于因不可抗力和不可预见的情形造成的各类直接或间接损失，
均不承担任何责任。
4. 对于任何本产品的使用行为，包括但不限于您自身和/或任何第三方的行为，
奇安信集团均不承担任何责任。
5. 对于从非奇安信集团指定途径以及从非奇安信集团发行的介质上获得的本
产品，奇安信集团无法保证其是否感染计算机病毒、是否隐藏有伪装的特洛
伊木马程序或者黑客软件。使用此类产品，将可能导致不可预测的风险，建


议用户不要轻易下载、安装、使用，奇安信集团不承担任何由此产生的一切
法律责任。
6. 上述免责声明适用于因任何性能故障、错误、遗漏、中断、删除、缺陷、操
作或传输延迟、电脑病毒、通信线路故障、失窃、毁坏、未经授权的访问、
篡改或使用（无论是出于违约、侵权、疏忽或任何其他诉因）而导致的任何
损害、责任或伤害。
7. 奇安信集团保留在不发布通知的情况下随时采取以下行动的权利： 在执行
常规或非常规维护、错误纠正或其他更改所必需时，中断或修改本产品的任
何组成部分的运行或功能。
8. 本声明受中华人民共和国法律的约束并依据其解释。
9. 在法律允许的最大范围内，本声明最终解释权归奇安信集团享有。


修订记录

| 字段名称 | 字段解释 |
| --- | --- |
| V1.0 | C 初版完成吴定波 2021-06-01 |
| V1.1 | A 增加安检合规和基线新字段吴定波 2021-07-26 |
| V1.2 | A 增加EDR新字段吴定波 2021-07-27 |
| V1.3 | A 增加终端审计字段吴定波 2022-01-19 |
| V1.4 | A 增加EDR新字段吴定波 2022-07-06 |
| V1.5 | A 增加弹框防护吴定波 2022-07-07 |
| V1.6 | A 增加syslog_topic 字段吴定波 2022-08-09 |
| V1.7 | A 增加管控（合并国产化相关的字段如上报时间、事件动作，日志风险级别，事件处理结果等），安全空间相关字段吴定波 2022-10-20 |
| V1.8 | A 增加终端概况、系统日志新字段（天擎 V10R6 以上批次支持） 韩禹 2022-12-09 |
| V1.9 | A 增加终端审计-系统账号审计字段2.12.6章节韩禹 20230315 |
| V1.10 | A 补充字段含义，命名为公共扩展字段 2.1.3；EDR告警单独拉出一个章节2.11韩禹 20230331 |
| V1.11 | A 1、 增加安全评估业务的日志， 3.14 章节 （10.7.0.1000 支持）； 2、 client_info 增加 asset_version、 asset_computer 、 online_info 字段，3.1.1 章节 （10.7.0.1000 支持） 韩禹 20230613 |
| V1.12 | M 修改3.15.1 章节， 增加event_result 的字典描述郝术青 20230319 |
| V1.13 | A/M 增加4.9.19 章节， 进程注入郝术青 20240524 |
| V1.14 | A/M 调整4.1 章节公共字段为2.1 章节字段释义，统一文档内ip 地址说明郝术青 20240701 版本 状 修订理由和内容摘要 修订人 批准 修订日期 态 人 版本 状 修订理由和内容摘要 修订人 批准 修订日期 态 人 |


版本 状 修订理由和内容摘要 修订人 批准 修订日期
态 人
A/M
V1.15 修改4.6.1 章节和4. 郝术青 20240710
6.2 章节的示例内容
和log_type 字段说
明；修改2.1.3 章
节，增加user_user_n
ame和user_name、s
earch_id、path3、pat
h_level3、type、sysl
og_topic字段说明
状态：C-创建，A-增加，M-修改，D-删除


数据安全分级标注说明
■ 数据分级 公开数据（Y） 内部数据（） 普通商秘（） 核心商秘（）
*数据分级标注及说明：
1、文档编写前, 应标注数据安全级别，默认为内部；
2、请根据文档内容评估数据安全级别，在对应数据级别（）中填写（Y）；
3、分级TIPS：
【核心商秘】：限于个别人、小范围共享和使用的信息，例如薪酬数据、未公开的产生严重危害的样
本等。如泄露将导致法律风险或者影响到社会公众利益或者严重的恶意竞争等；
【普通商秘】：限于特定人群、特定范围内共享和使用的信息，例如公司组织架构、产品样本集等。
如泄露存在合规风险或者可能影响社会公众个人利益或者存在一般恶意竞争的风险等；
【内部数据】：限于在公司范围内按需使用，除去公开数据、核心商秘、普通商秘，都为内部数据。
如泄露不存在法律合规风险或不存在影响社会公众个人利益的风险，但会产生轻微的恶意竞争风险等；
【公开数据】：对任何方面都无危害的、不会被任何方面进行利用的信息，例如官网上的产品简介
等。如泄露对任何方面都无影响。
更多分级Tips参考链接: https://sec.qianxin-inc.cn/data-security/data-classification-tips


目录

## 1 产品概述


### 1.1 产品简介


### 1.2 适用产品


### 1.3 符号约定


## 2 日志说明


### 2.1 字段释义


#### 2.1.1 终端信息（client_info）


#### 2.1.2 分组信息（group_info）


#### 2.1.3 终端扩展字段


## 3 配置说明


## 4 日志类型


### 4.1 病毒防护


#### 4.1.1 病毒查杀（antivirus_virus）


#### 4.1.2 查杀任务（antivirus_scan）


#### 4.1.3 攻击防护（attack_protection）


#### 4.1.4 系统防护（system_protection）


#### 4.1.5 网页安全防护（webpage_protection）


### 4.2 防火墙


#### 4.2.1 防火墙日志（firewall）


### 4.3 基线核查


#### 4.3.1 基线核查结果日志（baseline_check_result）


#### 4.3.2 基线检查明细日志（baseline_check_detail）


### 4.4 安检合规


#### 4.4.1 安检合规结果日志（security_check_result）


#### 4.4.2 安检合规明细日志 （security_check_detail）


### 4.5 终端管控


#### 4.5.1 进程管理日志(process_log）


#### 4.5.2 ssid 防护日志（ssid_log）


#### 4.5.3 能耗管理日志（energy_manage_log）


#### 4.5.4 违规外联日志(net_out_log)


#### 4.5.5 外设管控日志（external_device_alarm）


#### 4.5.6 远程协助日志（remote_assistance_log）



#### 4.5.7 远程文件传输日志(remote_assistance_file_transfer)


### 4.6 移动存储


#### 4.6.1 客户端日志（mobile_storage_client_log）


#### 4.6.2 web 端日志（mobile_storage_web_log）


### 4.7 DLP 数据防泄漏


#### 4.7.1 数据防泄漏（data_leakage_prevent）


### 4.8 EDR原始数据


#### 4.8.1 进程事件（process_details）


#### 4.8.2 IP 访问（ip_access）


#### 4.8.3 DNS 访问（dns_access）


#### 4.8.4 注册表变更（registry_changes）


#### 4.8.5 文件操作（file_operations）


#### 4.8.6 账户变更（account_changes）


#### 4.8.7 邮件附件传输（mail_files）


#### 4.8.8 U盘文件传输（udisk_files）


#### 4.8.9 IM/浏览器/下载工具文件传输（file_download）


#### 4.8.10 Powershell 命令执行（powershell_execute）


#### 4.8.11 命名管道事件（pipe_event）


#### 4.8.12 进程权限信息（process_access）


#### 4.8.13 WMI 事件（wmi_event）


#### 4.8.14 驱动文件加载（driver_loaded）


#### 4.8.15 映像文件加载（image_loaded）


#### 4.8.16 无文件脚本执行（memory_script_action）


#### 4.8.17 内网横向渗透（lateral_movement）


#### 4.8.18 内存执行事件（memory_shield）


#### 4.8.19 进程注入（process_injection）


### 4.9 EDR威胁告警（edr_alert）


### 4.10 终端审计


#### 4.10.1 文件审计(file_audit)


#### 4.10.2 IM审计(im_audit)


#### 4.10.3 打印审计(print_audit)


#### 4.10.4 邮件审计(mail_audit)


#### 4.10.5 网站审计(website_audit)


#### 4.10.6 系统账号审计(system_account_audit)



### 4.11 弹窗防护


#### 4.11.1 弹窗防护日志(popwnd_popup_log)


### 4.12 安全空间


#### 4.12.1 安全空间日志(secure_space_event_log)


### 4.13 安全评估


#### 4.13.1 安全评估日志(sec_assess_result)


### 4.14 补丁管理


#### 4.14.1 补丁日志（patch_log）


## 5 其他日志


### 5.1 终端概况


#### 5.1.1 终端概况(information_gathering_client_summary_result)


### 5.2 系统日志


#### 5.2.1 管理员日志(operation_audit_log)


#### 5.2.2 系统运行日志(system_runtime_log)


#### 5.2.3 系统升级日志(system_upgrade_log)



| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| collect_time | string | 终端日志采集时间 | "collect_time":1680000979280 |
| create_time | string | 日志生成时间 | "create_time":1680000967 |
| client_domain | string | 终端所在域 | |
| client_mid | string | 终端的唯一标识（旧字段，建议使用 client_id） | "client_mid":"1909aacaa9d3411b9237145b0bada7ee" |
| client_id | string | 终端id | “0545402- dbb47fcf82270fee5c7c3d4daded6379” |
| client_state | string | 终端状态。 0：DEFAULT //正常 1：DEL //已删除 2:CLEAR //离线清理 3：UNINSTALL //已 | "client_state":"0" |
| client_login_account | string | 终端登录操作系统账户 | "client_login_account":"hanyu" |
| client_create_time | string | 终端注册时间 | "client_create_time":"2023- 03-21T10:08:18Z" |
| client_name | string | 终端计算机名 | "client_name":"WIN- UMAG4B1GGKV" |
| client_activation | string | 终端操作系统是否激活 0：未激活； 1：激活。 | "client_activation":"0" |
| client_type | string | 客户端操作系统类型： win、winser、macos、 xc、xcser、linuxserver | "client_type":"win" |
| client_os | string | 终端操作系统。 win=0； win_server=1; linux=2; linux_server=3; mac_os=4; atm=5 | "client_os":"0" |
| client_os_version_release_id | string | 操作系统版本 | "client_os_version_release_id":"6.1" |
| client_os_version_main | string | 终端操作系统主版本 Windows 7 SP1" | "client_os_version_main":" |
| client_os_version_describe | string | 终端操作系统描述 | "client_os_version_describe ":"HomeBasic" |
| client_os_version_build_versionn_build_version |  | client_os_versio | string 终端操作系统build 版本号 "client_os_version_build_ve rsion":"7601:Service Pack 1" |
| client_os_bit | string | 操作系统位数： BIT_32 =0BIT_64=1 | "client_os_bit":"0" |
| client_ie_version | string | 终端操作系统 IE版本 | "client_ie_version":"8.0.7601.17514" |
| client_update_time | string | 终端信息更新时间 | "client_update_time":"2023- 03-28T09:38:53Z" |
| client_system_language | string | 终端系统语言 | "client_system_language":" zh-JT" |
| client_mac | string | 终端mac地址 | "client_mac":"00-0C-29-65- F1-53" |
| client_nic_list | string | 终端网卡列表（该字段已经废弃） | |
| client_report_ip | string | 终端本地 IPV4地址 | "client_report_ip":"192.168. 239.134" |
| client_report_ipv6 | string | 终端本地 IPV6地址 | |
| client_computer_working_group | string | 终端设备所在工作组 | "client_computer_working_group":"WORKGROUP" |
| client_core_nu | string | CPU 核心数 | "client_core_number":"2" |
| client_memory_size | string | 终端操作系统内存大小 | "client_memory_size":"2047" |
| client_sys_space | string | 终端系统盘剩余空间 | "client_sys_space":"45565" |
| group_tree_id | string | 终端分组 ID | "group_tree_id":"4e1d5f6ab 000000f" |
| group_node_path | string | 终端分组分级路径 | "group_node_path":"[\"\u5168\u7f51\u8ba1\u7b97\u673a\",\"hy\"]" |
| group_node_name | string | 分组名称 | "group_node_name":"hy" |
| group_oid | string | 组织 ID | "group_oid":"2811278348364284476" |
| group_node_idgroup_node_typeh_level10 | string | 终端分组id sting | "group_node_id":"4e33ecfae200000f" 分组类型 "group_node_type":"0" |
| asset_id |  | strint | 资产 ID "asset_id":2811278348364284476," |
| asset_oid | string | 组织 ID | "asset_oid":2715651939760080161 |
| auth_node_id | string | 权限配置分组节点 ID | "auth_node_id":"281438001 |
| ip | string | 终端通信 IPV4地址 | " ip":"172.24.28.235" |
| client_ip | string | 终端通信 IPV4地址 | "client_ip":"172.24.28.235" |
| user_name | string | 用户名 | |
| user_user_name | string | 用户名 | |
| search_id | string | 资产oid、资产id、 treeId、nodeId，以下划线 _ 连接。nodeId 就是当前终端分组的 id | "2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376" |
| path3 | string | 分组的分级名称，同 path_level3 | |
| path_level3 | string | 分组的分级名称 | |
| type | string | EDR 日志类型 | "process_details" |
| syslog_topic | string | 日志类型，EDR 日志类型字段为type | "antivirus_virus" |


表2.1.3扩展字段



## 3 配置说明

奇安信天擎支持配置多个 syslog外发地址，且每个地址可以配置不同的外发数
据，满足多样性的数据分析需求。具体配置如下：
入口：奇安信天擎管理中心>系统管理>系统设置>数据外发
开启后，需填写目的地址、端口、发送协议、字符处理方式以及发送内容；发送
协议支持TCP 和UDP，根据接受可靠性自行选择；字符处理方式支持选择是否支持多
字节unicode方式；发送内容支持病毒防护、防火墙、补丁管理、终端管控、EDR、
数据防泄漏、基线核查、移动存储、强制合规、终端审计、弹窗防护、安全空间、安
全评估终端概况、管理员日志、系统运行日志、系统更新日志。发送内容需有对应业
务许可时方可展示和选择。
备注：
除终端概况，其它 syslog日志都是实时转发，终端概况的日志，需要定时转发，
并支持转发频率：




## 4 日志类型


### 4.1 病毒防护


#### 4.1.1 病毒查杀（antivirus_virus）

日志格式示例:

```json
{"client_domain":null,"timing_plan_name":null,"file_path":"C:\\Users\\zhangpeng15\\Desktop\\宏病毒样本sample\\宏病毒样本sample\\出品部门牌_Key.vbs","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2811278348364284476"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl"},"mid":"1909aacaa9d3411b9237145b0bada7ee","client_type":"win","core_number":2,"mac":"00-0C-29-65-F1-53","update_time":"2023-03-28T06:38:53Z","ipv6":"","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1 HomeBasic","arch":1,"version":{"kernel_version":"7601:Service Pack 1","version":"6.1"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.239.134","create_time":"2023-03-21T10:08:18Z","os":0,"ip":"172.24.28.235","os_version":{"release_id":"6.1","build_version":"7601:Service Pack 1","main":"Windows 7 SP1","describe":"HomeBasic"},"sys_space":"45565","login_account":"zhangpeng15","memory_size":2047,"domain":"","name":"WIN-UMAG4B1GGKV","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4e1d5f6ab000000f","node_name":"hy","oid":"2811278348364284476","node_id":"2814380010620583951"}],"client_activation":"0","file_alarm_time":1679988244191261200,"client_core_number":"2","user_mobile_phone_number":null,"user_source_factor":null,"need_reboot":0,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":"0","asset_id":2811278348364284476,"client_type":"win","sync_time":1679988249,"file_create_time":1342688816000000000,"client_id":"8424338-de7f6819c3625af3402bd64422d1400a","asset_oid":2715651939760080161,"client_tos_dist":"Windows 7SP1 HomeBasic","client_state":"0","user_info":null,"client_login_account":"zhangpeng15","client_tos_os":1,"client_create_time":"2023-03-21T10:08:18Z","client_ip":"172.24.28.235","virus_name":"Adware.Agent.30f0fd07","group_node_path":"[\"全网计算机\",\"hy\"]","user_source_factor_id":null,"client_os_version_main":"Windows 7 SP1","user_email":null,"create_time":1679988243,"path_level10":null,"virus_type":"adware","client_os_version_describe":"HomeBasic","client_os_version_build_version":"7601:Service Pack 1","trigger_mode":2,"user_create_time":null,"client_memory_size":"2047","group_oid":"2811278348364284476","user_user_name":null,"group_node_id":"4e33ecfae200000f","client_ie_version":"8.0.7601.17514","sha1":"bf629dd7792044c8701d6939e66fe1e40fcba43d","client_tos_version":"6.1","login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"45565","guid":null,"collect_time":1679988249263,"group_tree_id":"4e1d5f6ab000000f","task_name":null,"scanners":"qce","client_report_ipv6":null,"client_computer_working_group":"WORKGROUP","user_state":null,"result":1,"origin_create_time":null,"user_third_id":null,"client_nic_list":"[]","client_report_ip":"192.168.239.134","client_os":"0","region_name":null,"user_source_factor_name":null,"client_name":"WIN-UMAG4B1GGKV","user_update_time":null,"auth_node_id":"2814380010620583951,4e33ecfae200000f","client_mac":"00-0C-29-65-F1-53","client_tos_arch":1,"user_group_info":null,"path_level1":"全网计算机","path_level2":"hy","path_level3":"hy","path_level4":"hy(本级)","path_level5":null,"client_system_language":"zh-JT","path_level6":null,"client_update_time":"2023-03-28T06:38:53Z","path_level7":null,"client_mid":"1909aacaa9d3411b9237145b0bada7ee","path_level8":null,"path_level9":null,"search_id":"2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951_4e33ecfae200000f","client_os_version_release_id":"6.1","group_node_name":"hy","user_group_names":null,"user_group_id":null,"syslog_topic":"antivirus_virus","md5":"b4b7b2baf26fc319ef817cb95d33ab59"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| virus_type | string | 病毒种类 "virus_type": { "malware": "危险程序", "adware": "广告程序", "joke": "恶作剧类程序", "backdoor": "后门程序", "constructor": "病毒生成器", "dropper": "木马释放器 ", "hackertool": "黑客程序 ", "packed": "可疑加壳的程序", "rootkit": "内核类恶意驱动", "trojan": "木马", "virus": "病毒", "worm": "蠕虫", "exploit": "漏洞攻击类", "bat": "脚本恶意文件", "trojandownloader": "下载者", "bootkit": "修改启动分 区的程序", "trojanspy": "间谍程序", "dos": "拒绝服务类程序 区的程序", "trojanspy": "间谍程序", "dos": "拒绝服务类程序 | “adware” |


区的程序",
"trojanspy": "间谍程序",
"dos": "拒绝服务类程序
",
"flooder": "泛洪攻击类
程序",
"trojanbanker": "网银木
马",
"plugin": "外挂类程序",
"virusorg": "病毒源",
"trojanclicker": "流量劫
持类程序",
"trojanproxy": "代理型木
马",
"trojandailer": "拨号型木
马",
"trojankeylogger": "键盘
记录器",
"ddos": "分布式拒绝服
务类程序",
"pua": "具有潜在风险的
程序",
"ransom": "勒索程序",
"rogue": "虚假告警类程
序",
"spammer": "被滥用的程
序",
"html": "网页恶意文件",


"js": "JS 脚本恶意文件",
"vbs": "VBS 脚本恶意文
件",
"powershell":
"POWERSHELL脚本恶
意文件",
"bash": "BASH 脚本恶
意文件",
"macro": "宏病毒",
"lnk": "危险的快捷方式
命令行",
"trojan.generic.b": "禁止
访问的程序",
"data stealing
application": "信息窃取
应用",
"theft application": "恶意
扣费应用",
"riskware": "风险应用"
},
如果值不在上面则显示
为危险程序
trigger_mode int 触发方式 0
0： 用户查杀


| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| task_name | string | 当前终端接到的查杀任务名称 | "task_name":"test_\u6740\u6bd2_0" |
| client_ip | string | 终端通信 IPV4地址 | "client_ip":"172.24.28.235" |
| virus_name | string | 病毒名称 | “Adware.Win32.Downloader. M” |
| md5 | string | 终端查杀病毒MD5 | “4d6e94a2729dd6d20b877564f68b6870” |
| sha1 | string | 终端查杀病毒SHA1 | “be4055f12258f191e86f3deb 96f01f8487efc524” |
| file_path | string | 文件路径 | “C:\Users\ysj\Desktop\samle\ qowl\4d6e94a2729dd6d20b877564f68b6870” |
| file_alarm_time | int64 | 文件告警时间 | 1612147464000000000 |
| scanners | string | 终端发现病毒的引擎 qce： 云查杀引擎 qowl： 启发式引擎 qde： 人工智能引擎 qre： 云规则引擎 bd： BitDefender查杀引擎 | "qowl" |
| result | int | 终端病毒处理结果 0： 未处理 1： 删除成功 2： 删除失败 3： 修复成功 4： 仅上报不处理 5： 重启删除 6： 添加信任 | 0 |
| timing_plan_name | string | 定时任务名称 | |
| sync_time | string | 数据源同步时间 | "sync_time":1680000979," |
| file_create_time | int64 | 文件创建时间 | 1595437648000000000 |
| need_reboot | int | 是否需要重启 0： 否 1： 是 | 0 |
| guid | string | 从查杀日志页面跳转过来时， 以此字段作为过滤参数 | "D288505E-55CA-466E- BD1E-95EEE4E8F800" |
| syslog_topic | string | 日志类型 | "antivirus_virus" |


#### 4.1.2 查杀任务（antivirus_scan）

日志格式示例:

```json
{"client_domain":"","group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"CRH","oid":"100103","node_id":"2713465372446557376"},"client_info":{"report_ip":"10.41.0.97","os":0,"create_time":"2021-04-02T08:50:34Z","ip":"10.41.0.97","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","sys_space":"32061","core_number":4,"login_account":"Administrator","mac":"00-50-56-80-C8-49","memory_size":6143,"update_time":"2021-04-02T08:50:34Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","domain":"","name":"Test-shifang-Win7","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"group_node_type":"0","scan_type":"customize_scan","client_os_bit":1,"asset_id":100103,"client_id":"8863058-d816e136fa1a79d971206d99b1a1418f","asset_oid":2643739354052240400,"client_state":0,"user_info":null,"client_login_account":"Administrator","client_create_time":"2021-04-02T08:50:34Z","client_ip":"10.41.0.97","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows 7 SP1","create_time":1617353783,"path_level10":"","client_os_version_describe":"Ultimate","trigger_mode":0,"client_os_version_build_version":"6.1.7601","group_oid":"100103","client_memory_size":6143,"group_node_id":"4b505991d600002904c00000","client_ie_version":"8.0.7601.17514","start_time":1617353766663364600,"login_user":null,"client_sys_space":"32061","guid":"C0953102-F942-4739-AE97-62FD849E5F65","group_tree_id":"4b5054c25a0004c0","collect_time":1617353785086,"scanners":"qce,qowl,qde,qre","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","result":4,"killings_count":0,"client_report_ip":"10.41.0.97","client_nic_list":[],"client_os":0,"client_name":"Test-shifang-Win7","time_used":17000000000,"auth_node_id":"2713465372446557376,4b505991d600002904c00000","client_mac":"00-50-56-80-C8-49","user_group_info":null,"path_level1":"全网计算机","path_level2":"CRH","path_level3":"hy","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-04-02T08:50:34Z","path_level8":"","client_mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","path_level9":"","search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000","group_node_name":"CRH","client_os_version_release_id":"","threatens_count":0,"scanned_files_count":2010,"syslog_topic":"antivirus_scan"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | “6869501- |
| guid | string | 使用该 id 作为查询参数，跳转到病毒日志页面 | "D288505E- 55CA-466E- BD1E- 95EEE4E8F800" |
| trigger_mode | int | 触发方式 0： 用户手动查杀 1： 用户定时查杀 2： 管理员任务查杀 3： 管理员定时查杀 4： 第三方+ID | 0 |
| scan_type | string | 扫描类型 fast_scan：快速扫描 full_scan：全盘扫描 customize_scan：自定义扫描 force_scan：强力查杀扫描 | ”fast_scan“ |
| start_time | int64 | 开始时间 | 1614506162082359100 |
| time_used | int64 | 扫描用时 | 11000000000 |
| scanned_files_c | int64 | 扫描文件数 | 1 |
| threatens_count | int | 发现威胁数 | 0 |
| killings_count | int | 清除病毒数 | 0 |
| result | int | 扫描结果 3： 管理员取消扫描 4： 扫描完成 5： 扫描超时 6： 用户取消扫描 8： 超时取消扫描 | 3 |
| scanners | string | 扫描引擎 qce： 云查杀引擎 qowl： 启发式引擎 qde： 人工智能引擎 qre： 云规则引擎 bd： BitDefender 查杀引擎 | "qce,qowl,qde, qre" |
| syslog_topic | string | 日志类型 | "antivirus_scan" |


#### 4.1.3 攻击防护（attack_protection）

日志格式示例：

```json
{"client_domain":"","group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"CRH","oid":"100103","node_id":"2713465372446557376"},"client_info":{"report_ip":"10.41.0.97","os":0,"create_time":"2021-04-02T08:50:34Z","ip":"10.41.0.97","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","sys_space":"31163","core_number":4,"login_account":"Administrator","mac":"00-50-56-80-C8-49","memory_size":6143,"update_time":"2021-04-02T09:37:55Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","domain":"","name":"Test-shifang-Win7","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":true,"system_language":"2052"},"client_activation":"1","attack_type":2,"subject":"iexplore.exe","client_core_number":4,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8863058-d816e136fa1a79d971206d99b1a1418f","asset_oid":2643739354052240400,"event_type":11,"client_state":0,"user_info":null,"client_login_account":"Administrator","client_create_time":"2021-04-02T08:50:34Z","client_ip":"10.41.0.97","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows 7 SP1","create_time":1617357947,"path_level10":"","client_os_version_describe":"Ultimate","trigger_mode":20,"client_os_version_build_version":"6.1.7601","group_oid":"100103","client_memory_size":6143,"group_node_id":"4b505991d600002904c00000","client_ie_version":"8.0.7601.17514","login_user":null,"attack_time":1617357947536497000,"client_sys_space":"31163","group_tree_id":"4b5054c25a0004c0","collect_time":1617357948759,"object":"hkey_local_machine\\software\\microsoft\\windows\\currentversion\run\\[testkey:set->testvalue]","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","result":1,"client_report_ip":"10.41.0.97","client_nic_list":[],"attack_cmd":"","client_os":0,"client_name":"Test-shifang-Win7","subject_path":"","auth_node_id":"2713465372446557376,4b505991d600002904c00000","client_mac":"00-50-56-80-C8-49","user_group_info":null,"path_level1":"全网计算机","path_level2":"CRH","path_level3":"hy","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-04-02T09:37:55Z","path_level8":"","client_mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","path_level9":"","search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000","group_node_name":"CRH","client_os_version_release_id":"","syslog_topic":"attack_protection_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | “6869501- 2abc31f9dcc3faf3be64ff3b1b5ffb4d” |
| trigger_mode | int | 触发方式 20： Win7 加固 21： XP 加固 22： 漏洞入侵防护 | 20 |
| attack_type | int | 攻击类型 1： 远程漏洞攻击 2： 浏览器漏洞攻击 3： 本地钓鱼攻击 | 1 |
| subject | string | 攻击对象 | ”winword.exe“ |
| subject_path | string | 对象路径 | “c:\programfiles\microsoftoffice\office15\winwo |
| object | string | 攻击目标 | ”c:\windows\system32 \cmd.exe“ |
| event_type | int | 事件类型 0： 加载恶意DLL 2： 创建恶意进程 3： 非法执行内存 4： 非法进程调用 5： 非法操作注册表 7： 非法打开进程对象 8： 非法读写磁盘 9：非法加载驱动 10：非法调试系统 11： 脚本攻击 hy14： 创建线程 32769： 文件读 32770： 文件写 32771： 文件创建 | 0 |
| attack_time | int64 | 攻击时间 | 1614577931968548600 |
| attack_cmd | string | 攻击指令 | “"C:\ProgramFiles\CommonFiles\MicrosoftShared\EQUATION\E QNEDT32.EXE" - Embedding” |
| result | int | 处理结果 0： 已放行 1： 已拦截 | 0 |
| syslog_topic | string | 日志类型 | attack_protection_log |


#### 4.1.4 系统防护（system_protection）

日志格式示例：

```json
{"client_domain":"","group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"CRH","oid":"100103","node_id":"2713465372446557376"},"client_info":{"report_ip":"10.41.0.97","os":0,"create_time":"2021-04-02T08:50:34Z","ip":"10.41.0.97","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","sys_space":"32061","core_number":4,"login_account":"Administrator","mac":"00-50-56-80-C8-49","memory_size":6143,"update_time":"2021-04-02T08:50:34Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","domain":"","name":"Test-shifang-Win7","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","defend_action":1,"client_core_number":4,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8863058-d816e136fa1a79d971206d99b1a1418f","asset_oid":2643739354052240400,"client_state":0,"user_info":null,"client_login_account":"Administrator","action":21,"client_create_time":"2021-04-02T08:50:34Z","client_ip":"10.41.0.97","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows 7 SP1","create_time":1617354719,"path_level10":"","client_os_version_describe":"Ultimate","trigger_mode":5,"client_os_version_build_version":"6.1.7601","group_oid":"100103","client_memory_size":6143,"group_node_id":"4b505991d600002904c00000","risk_file":"","client_ie_version":"8.0.7601.17514","sha1":"","login_user":null,"client_sys_space":"32061","subject_process":"C:\\Program Files\\Internet Explorer\\iexplore.exe","group_tree_id":"4b5054c25a0004c0","collect_time":1617354721095,"object":"172.104.73.9","event_count":3,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","client_report_ip":"10.41.0.97","client_nic_list":[],"client_os":0,"client_name":"Test-shifang-Win7","auth_node_id":"2713465372446557376,4b505991d600002904c00000","client_mac":"00-50-56-80-C8-49","user_group_info":null,"path_level1":"全网计算机","path_level2":"CRH","path_level3":"hy","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","risk_detail":"DriveTheLife CC IP","path_level7":"","client_update_time":"2021-04-02T08:50:34Z","path_level8":"","client_mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","path_level9":"","search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000","group_node_name":"CRH","client_os_version_release_id":"","event_time":1617354719000000000,"md5":"","syslog_topic":"system_protection_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| action | int | 行为： 0： 未知 1： 创建进程 2： 启动服务进程 3： 杀进程 4： 加载dll 5： 加载驱动 6： 创建文件 7： 删除文件 8： 重命名文件 9： 读文件 10： 写文件 11： 关闭文件 12： 创建目录 13： 删除目录 14： 重命名目录 15： 添加注册表 16： 删除注册表 17： 修改注册表 18： 添加注册表值 19： 删除注册表值 20： 重命名注册表值 21： 网络访问 22： 远程登录 256： 访问进程或线程 257： 创建事件 258： 打开事件 259： 重置事件 260： 发送消息 261： 写访问设备 262： 访问物理内存 263： 设置钩子 264： 访问键盘 265： 访问屏幕 266： 修改系统信息 267： 打开系统服务 268： 操作线程 269： 申请虚拟内存 336： 修改文件信息 337： 打开管道 338： 创建管道 339： 修改目录属性 416： 修改注册表值 417： 设置注册表值 418： 加载注册表HIV文件 65559： 修改DNS 65792： 创建账户 65793： 启用账户 （此事件 暂时没有事件对 应） 65794： 删除账户 65795： 监控行为 65796： 执行脚本文件 65797： 操作恶意文档 65798： 横向渗透 65799： 执行脚本命令 | 0 |
| client_id | string | 终端id | “6869501- 2abc31f9dcc3faf3be64ff3b1b5ffb4d” |
| defend_action | int | 防护动作 0： 允许操作 1： 阻止操作 2： 添加信任 3： 自动阻止 4： 自动允许 5： 清除成功 6： 清除失败 | 0 |
| event_count | int | 事件次数 | 1 |
| event_time | int64 | 事件时间 | 1611309624000000000 |
| md5 | string | MD5 | ”f6a3d38aa0ae08c3294d6ed26266693f“ |
| object | string | 客体 | ”C:\Users\Administrator\Desktop\PCHunter 64.exe“ |
| risk_detail | string | 风险描述 | ”HIPS.invade.ARP“ |
| risk_file | arraystring | 风险文件 | ”C:\\Users\\Administrator\\Desktop\\PCHunter64.exe“ |
| sha1 | string | SHA1 | ”9ced15d08ffddb01db 3912d8af14fb6cc91773f2“ |
| subject_process | string | 主体进程 | ”C:\Windows\explorer .exe“ |
| syslog_topic | string | 日志类型 | system_protection_log |
| trigger_mode | int | 触发方式 0： ARP 攻击防护 1： DNS 防护 2： VT内生防护 3： Web服务漏洞防护 4： 键盘记录防护 5： 僵尸网络攻击防护 6： 进程防护 7： 局域网文件防护 8： 勒索软件防护 9： 驱动防护 10： 网络攻击防护 11： 网络入侵防护 12： 网页安全防护 13： 系统账号防护 14： 远程登录防护 15： 注册表防护 16： 下载防护 17： IM 防护 18： 邮件防护 19： 文件系统防护 20： 终端本地使用,WIN7 加 固(无用) 21： 终端本地使用,XP 加固 (无用) 22： (占位无用) 23： 终端本地使用,用户操作 24： 无文件攻击防护 25： 文档攻击防护 26： 横移渗透攻击防护 27： 内存攻击防护 28：挖矿软件防护 8： 勒索软件防护 9： 驱动防护 10： 网络攻击防护 11： 网络入侵防护 12： 网页安全防护 13： 系统账号防护 14： 远程登录防护 15： 注册表防护 16： 下载防护 17： IM 防护 18： 邮件防护 19： 文件系统防护 20： 终端本地使用,WIN7 加 固(无用) 21： 终端本地使用,XP 加固 (无用) 22： (占位无用) 23： 终端本地使用,用户操作 24： 无文件攻击防护 25： 文档攻击防护 26： 横移渗透攻击防护 27： 内存攻击防护 28：挖矿软件防护 | 0 |


#### 4.1.5 网页安全防护（webpage_protection）

日志格式示例：

```json
{"client_domain":"","group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"CRH","oid":"100103","node_id":"2713465372446557376"},"client_info":{"report_ip":"10.41.0.97","os":0,"create_time":"2021-04-02T08:50:34Z","ip":"10.41.0.97","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","sys_space":"32061","core_number":4,"login_account":"Administrator","mac":"00-50-56-80-C8-49","memory_size":6143,"update_time":"2021-04-02T08:50:34Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","domain":"","name":"Test-shifang-Win7","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8863058-d816e136fa1a79d971206d99b1a1418f","asset_oid":2643739354052240400,"client_state":0,"user_info":null,"client_login_account":"Administrator","client_create_time":"2021-04-02T08:50:34Z","client_ip":"10.41.0.97","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows7 SP1","create_time":1617354719,"path_level10":"","client_os_version_describe":"Ultimate","client_os_version_build_version":"6.1.7601","group_oid":"100103","client_memory_size":6143,"group_node_id":"4b505991d600002904c00000","client_ie_version":"8.0.7601.17514","login_user":null,"client_sys_space":"32061","group_tree_id":"4b5054c25a0004c0","collect_time":1617354721095,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","client_report_ip":"10.41.0.97","client_nic_list":[],"client_os":0,"client_name":"Test-shifang-Win7","auth_node_id":"2713465372446557376,4b505991d600002904c00000","client_mac":"00-50-56-80-C8-49","user_group_info":null,"path_level1":"全网计算机","path_level2":"CRH","path_level3":"hy","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-04-02T08:50:34Z","path_level8":"","client_mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","path_level9":"","search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000","group_node_name":"CRH","client_os_version_release_id":"","event_time":1617354719000000000,"visit_ip":"45.199.111.204","visit_domain":"jsssh.cn","protect_action":0,"protect_details":0,"syslog_topic":"webpage_protection_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | “6869501- 2abc31f9dcc3faf3be64ff3b1b5ffb4d” |
| event_time | int64 | 事件时间 | 1612231755116423800 |
| visit_ip | string | 访问 IP | ”45.199.111.204“ |
| visit_domain | string | 访问域名 | ”jsssh.cn“ |
| protect_action | int | 防护动作 | 0 |
| protect_details | int | 防护详情 0： 检测到挂马网页 1： 检测到篡改首页网址 2： 检测到钓鱼欺诈页面 3： 检测到恶意软件下载地址 4： 检测到木马网站网址 5： 检测到僵尸网络地址 6： 检测到C2攻击网址 7： 管理员禁止访问网址(P2) | 0 |
| syslog_topic | string | 日志类型 | webpage_protection_log |


### 4.2 防火墙


#### 4.2.1 防火墙日志（firewall）

日志格式示例：

```json
{"client_domain":"","group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"CRH","oid":"100103","node_id":"2713465372446557376"},"client_info":{"report_ip":"10.41.0.97","os":0,"create_time":"2021-04-02T08:50:34Z","ip":"10.41.0.97","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","sys_space":"31163","core_number":4,"login_account":"Administrator","mac":"00-50-56-80-C8-49","memory_size":6143,"update_time":"2021-04-02T09:37:55Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","domain":"","name":"Test-shifang-Win7","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":true,"system_language":"2052"},"dst_hostname":"*.qq.com","client_activation":"1","client_core_number":4,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8863058-d816e136fa1a79d971206d99b1a1418f","asset_oid":2643739354052240400,"protocol":"1","client_state":0,"user_info":null,"client_login_account":"Administrator","client_create_time":"2021-04-02T08:50:34Z","client_ip":"10.41.0.97","group_node_path":"[\"test\"]","client_os_version_main":"Windows 7 SP1","create_time":1617356726,"rule_name":"test","path_level10":"","client_os_version_describe":"Ultimate","client_os_version_build_version":"6.1.7601","group_oid":"100103","client_memory_size":6143,"group_node_id":"4b505991d600002904c00000","client_ie_version":"8.0.7601.17514","login_user":null,"intercept_time":1617356717000779000,"client_sys_space":"31163","group_tree_id":"4b5054c25a0004c0","collect_time":1617356727679,"client_report_ipv6":"","intercept_count":2,"client_computer_working_group":"WORKGROUP","dst_ip":"14.18.245.237","src_ip":"10.41.0.97","client_report_ip":"10.41.0.97","client_nic_list":[],"client_os":0,"client_name":"Test-shifang-Win7","direction":"2","auth_node_id":"2713465372446557376,4b505991d600002904c00000","src_mac":"000000000000","client_mac":"00-50-56-80-C8-49","user_group_info":null,"path_level1":"test","path_level2":"CRH","path_level3":"CRH(test)","permission":"0","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-04-02T09:37:55Z","dst_mac":"000000000000","path_level8":"","client_mid":"09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61","path_level9":"","search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000","rule_id":"c68176f6-3821-4751-be1a-f208f69fef34","src_port":49881,"group_node_name":"CRH","client_os_version_release_id":"","dst_port":80,"syslog_topic":"firewall"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | “6869501- 2abc31f9dcc3faf3be64ff3b1b5ffb4d” |
| rule_id | string | 规则id | ”1688a57c-4685- 40d6-98b8- 9b581ca1ad18“ |
| rule_name | string | 规则名称 | ”test“ |
| permission | string | 操作 ”0“： ”拒绝“ “1”： “允许” | ”0“ |
| intercept_time | int64 | 拦截时间 | 1614527988000373000 |
| protocol | string | 协议 “0”： "任意" ”1“： "TCP" “2”： "UDP" | ”0“ |
| dst_ip | string | 目的地址 IP | ”192.168.42.136“ |
| dst_hostname | string | 目的地址域名 | ”*.qq.com“ |
| dst_port | int | 目的端口 | 80 |
| src_port | int | 源端口 | 53434 |
| intercept_count | int | 拦截次数 | 1 |
| direction | string | 流向 ”0“： “任意” ”1“： ”流入“ ”2“： ”流出“ | ”0“ |
| src_ip | string | 源地址 IP | ”103.114.156.43“ |
| src_mac | string | 源MAC 地址 | |
| dst_mac | string | 目的MAC 地址 | |
| syslog_topic | string | 日志类型 | firewall |


### 4.3 基线核查


#### 4.3.1 基线核查结果日志（baseline_check_result）

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2824526863441854789"},"id":"skylar_console_id"},"id":"console-0"},"mid":"a9e9ad68245c374bc91c54faf756d2ec114c9a2030e8b80b984d177020b04cc8","client_type":"win","core_number":8,"mac":"FA-16-3C-61-27-C8","update_time":"2023-06-12T08:04:11Z","ipv6":"","ie_version":"11.0.15063.0","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 10Enterprise","arch":2,"version":{"kernel_version":"15063.483","version":"1703"}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"10.48.57.101","create_time":"2023-06-12T08:04:11Z","os":0,"asset_version":{"update_time":"2023-06-12T08:04:11Z","peripheral_devices_version":"2023.06.05.2114","create_time":"2023-06-12T08:04:11Z","software_library_version":"2023.06.09.1516","virus_bd_version":"2023.05.21.1001","delete_at":"1970-01-01T00:00:00Z","virus_version":"2023.05.21.3001","patch_version":"2023.02.15.1000","main_program_version":"10.7.0.1000"},"ip":"10.48.57.101","os_version":{"release_id":"1703","build_version":"15063.483","main":"Windows 10","describe":"Enterprise"},"asset_computer":{"update_time":"2023-06-12T08:04:14Z","create_time":"2023-06-12T08:04:14Z","board_serial_number":"58577bc3-bc84-44e9-9f0a-47feeb446873","board_model":"","delete_at":"1970-01-01T00:00:00Z","board_bios":"SeaBIOS 1.11.0-2.el7:04/01/2014","brand_model":"RDOOpenStack Compute(Virtual Machine)","board_chipset":"PCI to ISABridge","board_temperature":""},"sys_space":"71645","login_account":"tianqing","memory_size":16383,"domain":"","name":"QAX02V","nic_list":[],"activation":false,"online_info":{"last_time":"2023-06-12T09:30:11.008757800Z","is_online":true,"state":0}},"group_info":[{"node_type":0,"tree_id":"4e8603d7fc003ac5","node_name":"wangyg","oid":"2824526863441854789","node_id":"2829107104009173701"}],"client_activation":"0","client_core_number":8,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":1,"asset_id":2824526863441854789,"client_type":"win","collect_time_date":null,"client_id":"3936243-699e3fd605913eeafbc91b33cc107cf7","asset_oid":2715651939760080161,"score":90,"client_tos_dist":"Windows 10Enterprise","client_state":0,"user_info":null,"client_login_account":"tianqing","client_tos_os":1,"client_create_time":"2023-06-12T08:04:11Z","client_ip":"10.48.57.101","group_node_path":"[\"全网终端\",\"wangyg\"]","user_source_factor_id":null,"client_os_version_main":"Windows10","user_email":null,"create_time":1686562290,"level":3,"path_level10":"","pass_num":17,"client_os_version_describe":"Enterprise","client_os_version_build_version":"15063.483","user_create_time":null,"client_memory_size":16383,"group_oid":"2824526863441854789","user_user_name":null,"raw_msg":null,"group_node_id":"4e8609a858003ac5","client_ie_version":"11.0.15063.0","not_fix_num":10,"client_tos_version":"1703","task":"{601E663F-A118-4C74-B60C-BC86CF75BDFF}","login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"71645","collect_time":1686562302612,"group_tree_id":"4e8603d7fc003ac5","dev_type":null,"collect_time_hour":null,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","user_state":null,"result":0,"user_third_id":null,"log_type":null,"client_nic_list":"[]","client_report_ip":"10.48.57.101","client_os":0,"fail_num":10,"user_source_factor_name":null,"client_name":"QAX02V","user_update_time":null,"auth_node_id":"2829107104009173701,4e8609a858003ac5","client_mac":"FA-16-3C-61-27-C8","op":1,"user_group_info":null,"client_tos_arch":2,"path_level1":"全网终端","path_level2":"wangyg","path_level3":"wangyg","collect_ip":null,"path_level4":"wangyg(本级)","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-06-12T08:04:11Z","path_level7":"","serial_num":null,"check_status":1,"client_mid":"a9e9ad68245c374bc91c54faf756d2ec114c9a2030e8b80b984d177020b04cc8","path_level8":"","search_id":"2715651939760080161_2824526863441854789_4e8603d7fc003ac5_2829107104009173701_4e8609a858003ac5","path_level9":"","client_os_version_release_id":"1703","group_node_name":"wangyg","user_group_names":null,"net_dom":null,"dev_ip":null,"not_num":0,"user_group_id":null,"syslog_topic":"baseline_check_result"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端 ID，终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| score | int | 终端得分 | 90 |
| pass_num | int | 检查通过项数 | 2 |
| fail_num | int | 检查未通过项数 | 2 |
| not_fix_num | int | 未修复未通过项数 | 1 |
| not_num | int | 未检查项数 | 1 |
| level | int | 安全级别：1 高危，2中危，3低危，4安全 | 2 |
| check_status | int | 1检查完成，0检查中断 | 0 |
| op | int | 操作来源，1策略执行，2任务执行 | 1 |
| task | string | 一次核查任务的唯一标识 | “{7F9EAB2A-A38A- 4A9D-B4CF- DE9EE3194160}” |
| result | int | 1通过，2不通过，0 表示非按检查结果 | 1 |
| syslog_topic | string | 日志类型 | baseline_check_result |


#### 4.3.2 基线检查明细日志（baseline_check_detail）

日志格式示例：

```json
{"client_domain":"ESG.360ES.CN","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"skylar_console_id"},"id":"center"},"mid":"c735212406352838244575b95f07f07f5fc5d4127d55862a8ee13ec46a049442","client_type":"win","core_number":4,"mac":"4C-CC-6A-E9-D6-3D","update_time":"2021-07-26T01:21:08Z","ie_version":"11.0.9600.19597","computer_working_group":"","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1 Enterprise","arch":2,"version":{"kernel_version":"6.1.7601","version":""}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"2052","report_ip":"10.75.177.36","os":0,"create_time":"2021-07-16T01:48:44Z","ip":"172.16.0.0","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Enterprise"},"sys_space":"30206","login_account":"lenovo","memory_size":16274,"domain":"ESG.360ES.CN","name":"A003076-PC01","nic_list":[],"activation":true},"group_info":[{"node_type":3,"tree_id":"4bb48d6fec00015b","node_name":"创新BG","oid":"100231","node_id":"z_2727659524106813897"}],"client_activation":"1","client_core_number":4,"user_mobile_phone_number":"","user_source_factor":"third","user_mobile_phone_country_code":0,"group_node_type":"3","client_os_bit":1,"asset_id":100231,"client_type":"win","client_id":"0500428-c2d3492c62cff604846b34c4f648c3c9","asset_oid":2653788242175861718,"score":1,"client_tos_dist":"Windows 7 SP1 Enterprise","client_state":0,"user_info":{"third_id":"24524516771fdf9f00524f89bce1e30f","update_time":"2021-07-26T01:21:35.023683Z","create_time":"2021-07-09T06:22:57.864168Z","user_name":"qinxin","mobile_phone":{"country_code":0,"number":""},"source_factor_id":"2727659512101077449","source_factor_name":"","real_name":"秦鑫","state":"ENABLE","source_factor":"third","email":"qinxin@qianxin.com"},"client_login_account":"lenovo","client_tos_os":1,"client_create_time":"2021-07-16T01:48:44Z","client_ip":"172.16.0.0","sectors_data":[{"state":true,"key":{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727659524106879433"}}],"group_node_path":"[\"全网计算机\",\"组织架构\",\"StaffUser\",\"产品管理委员会\",\"创新BG\"]","user_source_factor_id":"2727659512101077449","client_os_version_main":"Windows 7 SP1","user_email":"qinxin@qianxin.com","create_time":1627269682,"path_level10":"","client_os_version_describe":"Enterprise","client_os_version_build_version":"6.1.7601","user_create_time":"2021-07-09T06:22:57.864168Z","client_memory_size":16274,"group_oid":"100231","user_user_name":"qinxin","check_std":{"check_std":{"en-us":"Disabled","zh-tw":"","zh-cn":"已禁用"}},"group_node_id":"","client_ie_version":"11.0.9600.19597","client_tos_version":"","task":"{9546E589-97EA-42FF-BCDD-6FD76A1C7D9B}","login_user":{"update_time":"2021-07-26T01:21:35Z","create_time":"2021-07-16T01:49:11Z","staff_id":{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727659537365729737"}},"user_id":"2727659537365729737","user_real_name":"秦鑫","client_sys_space":"30206","name":"1015","collect_time":1627269683425,"group_tree_id":"4bb48d6fec00015b","client_report_ipv6":"","client_computer_working_group":"","user_state":"ENABLE","result":0,"user_third_id":"24524516771fdf9f00524f89bce1e30f","client_nic_list":[],"client_report_ip":"10.75.177.36","reject":0,"scope":9005,"client_os":0,"user_source_factor_name":"","client_name":"A003076-PC01","user_update_time":"2021-07-26T01:21:35.023683Z","auth_node_id":"","client_mac":"4C-CC-6A-E9-D6-3D","user_group_info":[{"meta":{"third_id":"bc3e699f02c7d7488f31dba79a9fae5c","has_children":false,"create_time":"2021-07-09T06:22:50Z","third_parent_id":"","source":"THIRD","leader_ids":[],"is_root":false,"update_time":"2021-07-09T06:22:50Z","parent_id":{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727659524106813897"},"name":"创新BG","creator_id":{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"0"},"ancestor_names":["","组织架构","Staff User","产品管理委员会"],"state":"ENABLE","ancestor_ids":[{"id":"0"},{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727570280632287594"},{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727659524080009673"},{"asset_id":{"oid":"2653788242175861718","id":"100231"},"id":"2727659524106813897"}],"order":1,"desc":""},"version":"32760956988948741"}],"client_tos_arch":2,"path_level1":"","path_level2":"","path_level3":"","path_level4":"","path_level5":"","client_system_language":"2052","path_level6":"","client_update_time":"2021-07-26T01:21:08Z","path_level7":"","client_mid":"c735212406352838244575b95f07f07f5fc5d4127d55862a8ee13ec46a049442","path_level8":"","search_id":"2653788242175861718_100231_4bb48d6fec00015b_2727570280246411611_z_2727570280632287594_z_2727659524080009673_z_2727659524106813897_z_2727659524106879433","path_level9":"","client_os_version_release_id":"","group_node_name":"","user_group_names":"创新BG","user_group_id":"2727659524106879433","syslog_topic":"baseline_check_detail"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e |
| result | int | 检查结果， 0 检查不通过（需手动修复） 1 检查通过 2 自动修复完成 3 自动修复失 4 未检查 5 检查异常（不扣分） | 0 |
| scope | int | 检查范围 (9005 系统配置检查) (9006 系统动态检查) (9007 系统静态检查) | 9005 |
| score | int | 扣分标准 | 10 |
| check_std | string | 检查标准 | “{ "check_std":{"zh- cn":"密码", "en- us": "Password"}}” |
| task | string | 一次核查任务唯一标识 | “{7F9EAB2A-A38A- 4A9D-B4CF- DE9EE3194160}” |
| name | string | 检查项名称 | 1015 |
| reject | int | 0: 不是否决项 1: 是否决项 syslog_topic string 日志类型 baseline_check_detail syslog_topic string 日志类型 baseline_check_detail | 1 |


syslog_topic string 日志类型 baseline_check_detail

### 4.4 安检合规


#### 4.4.1 安检合规结果日志（security_check_result）

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2811278348364284476"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl"},"mid":"1909aacaa9d3411b9237145b0bada7ee","client_type":"win","core_number":2,"mac":"00-0C-29-65-F1-53","update_time":"2023-03-28T06:38:53Z","ipv6":"","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1HomeBasic","arch":1,"version":{"kernel_version":"7601:Service Pack1","version":"6.1"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.239.134","create_time":"2023-03-21T10:08:18Z","os":0,"ip":"172.24.28.235","os_version":{"release_id":"6.1","build_version":"7601:Service Pack 1","main":"Windows 7SP1","describe":"HomeBasic"},"sys_space":"45565","login_account":"zhangpeng15","memory_size":2047,"domain":"","name":"WIN-UMAG4B1GGKV","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4e1d5f6ab000000f","node_name":"hy","oid":"2811278348364284476","node_id":"2814380010620583951"}],"client_activation":"0","client_core_number":2,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":0,"asset_id":2811278348364284476,"client_type":"win","client_id":"8424338-de7f6819c3625af3402bd64422d1400a","asset_oid":2715651939760080161,"score":89,"client_tos_dist":"Windows 7 SP1HomeBasic","client_state":0,"user_info":null,"client_login_account":"zhangpeng15","client_tos_os":1,"client_create_time":"2023-03-21T10:08:18Z","client_ip":"172.24.28.235","group_node_path":"[\"全网计算机\",\"hy\"]","user_source_factor_id":null,"not_check_num":0,"client_os_version_main":"Windows 7SP1","user_email":null,"create_time":1679988250,"path_level10":"","pass_num":4,"client_os_version_describe":"HomeBasic","client_os_version_build_version":"7601:Service Pack1","user_create_time":null,"client_memory_size":2047,"group_oid":"2811278348364284476","user_user_name":null,"group_node_id":"4e33ecfae200000f","client_ie_version":"8.0.7601.17514","client_tos_version":"6.1","task":"{C741FAED-625F-47B8-94E2-1EA0878B877E}","login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"45565","collect_time":1679988255877,"group_tree_id":"4e1d5f6ab000000f","repair_num":0,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","all_num":15,"user_state":null,"user_third_id":null,"check_result":1,"client_nic_list":"[]","client_report_ip":"192.168.239.134","client_os":0,"fail_num":11,"user_source_factor_name":null,"client_name":"WIN-UMAG4B1GGKV","user_update_time":null,"auth_node_id":"2814380010620583951,4e33ecfae200000f","client_mac":"00-0C-29-65-F1-53","user_group_info":null,"client_tos_arch":1,"path_level1":"全网计算机","path_level2":"hy","path_level3":"hy","path_level4":"hy(本级)","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-03-28T06:38:53Z","path_level7":"","client_mid":"1909aacaa9d3411b9237145b0bada7ee","path_level8":"","search_id":"2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951_4e33ecfae200000f","path_level9":"","client_os_version_release_id":"6.1","group_node_name":"hy","user_group_names":null,"user_group_id":null,"syslog_topic":"security_check_result"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | AssetId.oid |
| asset_id | int64 | 资产 ID | AssetId.id |
| client_id | string | 终端在组织内的唯一标志 | ClientId.id |
| score | int | 得分 | |
| repair_num | int | 已修复项 | |
| pass_num | int | 检查合规项数 | |
| fail_num | int | 检查不合规项数 | |
| not_check_num | int | 未检查项 | |
| all_num | int | 总数 | |
| check_result | int | 检查结果： 1 通过 0 不通过 | |
| syslog_topic | string | 日志类型 | security_check_result |


#### 4.4.2 安检合规明细日志 （security_check_detail）

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2811278348364284476"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl"},"mid":"16fd9fb4553eb8fc810301a8c89ac4c84936488a76ba21365c3991b036565ae9","client_type":"win","core_number":4,"mac":"00-0C-29-3E-7F-6B","update_time":"2023-03-28T07:11:44Z","ipv6":"","ie_version":"6.0.2900.5512","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows XP SP3Professional","arch":1,"version":{"kernel_version":"2600.xpsp.080413-2111:Service Pack3","version":"5.1"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.87.154","create_time":"2023-03-28T07:02:43Z","os":0,"ip":"172.24.19.50","os_version":{"release_id":"5.1","build_version":"2600.xpsp.080413-2111:Service Pack 3","main":"Windows XPSP3","describe":"Professional"},"sys_space":"16574","login_account":"Administrator","memory_size":3071,"domain":"","name":"TEST-F0DFA94F76","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4e1d5f6ab000000f","node_name":"全网计算机","oid":"2811278348364284476","node_id":"4e1d5f6ab000000f"}],"client_activation":"0","client_core_number":4,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":0,"asset_id":2811278348364284476,"client_type":"win","client_id":"4284721-36245ea9ccda526974cb0ef226882228","asset_oid":2715651939760080161,"score":1,"client_tos_dist":"Windows XP SP3Professional","client_state":0,"user_info":null,"client_login_account":"Administrator","client_tos_os":1,"client_create_time":"2023-03-28T07:02:43Z","client_ip":"172.24.19.50","group_node_path":"[\"全网计算机\"]","user_source_factor_id":null,"client_os_version_main":"Windows XPSP3","user_email":null,"create_time":1679990047,"path_level10":"","client_os_version_describe":"Professional","client_os_version_build_version":"2600.xpsp.080413-2111:ServicePack3","user_create_time":null,"client_memory_size":3071,"group_oid":"2811278348364284476","user_user_name":null,"check_std":{"en-us":"90 Days","zh-tw":"90天","zh-cn":"90天"},"group_node_id":"2814380010620583951","client_ie_version":"6.0.2900.5512","client_tos_version":"5.1","task":"{5A93F9FA-EA47-4E24-8F7A-12AEF5BDC2F8}","login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"16574","name":"1000","collect_time":1679990051265,"group_tree_id":"4e1d5f6ab000000f","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","user_state":null,"result":0,"user_third_id":null,"client_nic_list":"[]","client_report_ip":"192.168.87.154","scope":9005,"client_os":0,"user_source_factor_name":null,"client_name":"TEST-F0DFA94F76","user_update_time":null,"auth_node_id":"2814380010620583951","client_mac":"00-0C-29-3E-7F-6B","user_group_info":null,"client_tos_arch":1,"path_level1":"全网计算机","path_level2":"全网计算机","path_level3":"全网计算机(本级)","path_level4":"","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-03-28T07:11:44Z","path_level7":"","client_mid":"16fd9fb4553eb8fc810301a8c89ac4c84936488a76ba21365c3991b036565ae9","path_level8":"","search_id":"2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951","path_level9":"","client_os_version_release_id":"5.1","group_node_name":"全网计算机","user_group_names":null,"user_group_id":null,"syslog_topic":"security_check_detail"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | AssetId.oid |
| asset_id | int64 | 资产 ID | AssetId.id |
| client_id | string | 终端在组织内的唯一标志 | ClientId.id |
| name | string | 检查项名称，终端中文或者英文展示 直接上报字符串 UTF- 8 | |
| scope | int | 检查范围。(9005 系统配置检查) (9006 系统动态检查) (9007系统静态检查) | |
| check_std | string | 检查标准。终端中文或者英文展示 直接上报字符串 UTF-8 | |
| score | int | 扣分标准 | |
| result | int | 检查结果： 0 检查不通过（需手动修 | |
| task | string | 日志批次：一次核查任务唯一标识 | |
| syslog_topic | string | 日志类型 | security_check_detail |
| collect_time | string | 终端日志采集时间 | "collect_time":1680000979280 |
| create_time | string | 日志生成时间 | "create_time":1680000967 |
| client_domain | string | 终端所在域 | |
| client_mid | string | 终端的唯一标识（旧字段，建议使用client_id） | "client_mid":"1909aacaa9d3411b9237145b0bada7ee" |
| client_state | string | 终端状态。 0：DEFAULT //正常 1：DEL //已删除 2:CLEAR //离线清理 3：UNINSTALL //已卸载 | "client_state":"0" |
| client_login_accountclient_create_timeime | string | 终端登录操作系统账户 client_create_t | "client_login_account ":"hanyu" string 终端注册时间 "client_create_time":" 2023-03- 21T10:08:18Z" |
| client_name | string | 终端计算机名 | "client_name":"WIN- UMAG4B1GGKV" |
| client_activation | string | 终端操作系统是否激活 0：未激活； 1：激活。 | "client_activation":"0" |
| client_type | string | 客户端操作系统类型： win、winser、macos、xc、 xcser、linuxserver | "client_type":"win" |
| client_os | string | 终端操作系统。 win=0； win_server=1; linux=2; linux_server=3; mac_os=4; atm=5 | "client_os":"0" |
| client_os_version_release_id | string | 操作系统版本 | "client_os_version_release_id":"6.1" |
| client_os_version_main | string | 终端操作系统主版本 | "client_os_version_main":"Windows 7 SP1" |
| client_os_version_describe | string | 终端操作系统描述 | "client_os_version_describe":"HomeBasic" |
| client_os_version_build_version | string | 终端操作系统build 版本号 rvice Pack 1" | "client_os_version_build_version":"7601:Se |
| client_os_bit | string | 操作系统位数： BIT_32 =0BIT_64=1 | "client_os_bit":"0" |
| client_ie_versionclient_update_timetime | string | 终端操作系统 IE版本 client_update_ | "client_ie_version":"8. 0.7601.17514" string 终端信息更新时间 "client_update_time": "2023-03- 28T09:38:53Z" |
| client_system_language | string | 终端系统语言 | "client_system_language":"zh-JT" |
| client_mac | string | 终端mac地址 | "client_mac":"00-0C- 29-65-F1-53" |
| client_nic_list | string | 终端网卡列表 | |
| client_report_ip | string | 终端本地 IPV4地址 | "client_report_ip":"192.168.239.134" |
| client_report_ipv6 | string | 终端本地 IPV6地址 | |
| client_computer_working_group | string | 终端设备所在工作组 | "client_computer_working_group":"WORK GROUP" |
| client_core_number | string | CPU 核心数 | "client_core_number": "2" |
| client_memory_size | string | 终端操作系统内存大小 | "client_memory_size" :"2047" |
| client_sys_space | string | 终端系统盘剩余空间 5565" | "client_sys_space":"4 |
| group_tree_id | string | 终端分组 ID | "group_tree_id":"4e1d 5f6ab000000f" |
| group_node_path | string | 终端分组分级路径 | "group_node_path":"[\ "\u5168\u7f51\u8ba1\ u7b97\u673a\",\"hy\"] " |
| group_node_name | string | 分组名称 | "group_node_name":" hy" |
| group_oid | string | 组织 ID | "group_oid":"2811278348364284476" |
| group_node_idgroup_node_type | string | 终端分组id sting | "group_node_id":"4e33ecfae200000f" 分组类型 "group_node_type":"0 " |
| path_level1 | string | 分组的分级名称 | |
| path_level2 | string | 分组的分级名称 | |
| path_level3 | string | 分组的分级名称 | |
| path_level4 | string | 分组的分级名称 | |
| path_level5 | string | 分组的分级名称 | |
| path_level6 | string | 分组的分级名称 | |
| path_level7 | string | 分组的分级名称 | |
| path_level8 | string | 分组的分级名称 | |
| path_level9 | string | 分组的分级名称 | |
| path_level10 | string | 分组的分级名称 | |
| auth_node_id | string | 权限配置分组节点 ID | "auth_node_id":"2814380010620583951,4e |


33ecfae200000f"

### 4.5 终端管控


#### 4.5.1 进程管理日志(process_log）

日志格式示例：

```json
{"client_domain":"","group_info":[{"node_type":0,"tree_id":"4afde976be0080a1","node_name":"testvbb","oid":"100103","node_id":"2701865912092360865"}],"client_info":{"report_ip":"192.168.217.137","os":0,"create_time":"2021-01-27T06:32:55Z","ip":"192.168.129.0","os_version":{"release_id":"1909","build_version":"10.0.18363","main":"Windows 10","describe":"Professional"},"mid":"f0322eabcfae08dd138fa7af42614ed25f03cfdbc0a0d65aeef0c0b575dc493e","sys_space":"26262","core_number":4,"login_account":"vbb","mac":"00-0C-29-14-90-32","memory_size":4095,"update_time":"2021-03-25T08:02:25Z","ie_version":"11.0.18362.1","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-3162Q7H","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"mode":0,"path":"D:\\PROGRAMDATA","activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"permission":1,"report_type":1,"action":1,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8763344-22bf7c069ba34fd225ffbf178d46cbcf","asset_oid":2643739354052240311,"type":1,"group_name":"全网计\\","client_state":0,"client_login_account":"vbb","client_create_time":"2021-01-27T06:32:55Z","content":"test","process_id":"test","process_name":"chrome.exe","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows 10","create_time":1617096306,"path_level10":"","client_os_version_describe":"Professional","client_os_version_build_version":"10.0.18363","group_oid":"100103","client_memory_size":4095,"group_node_id":"4b46d5527c0000a885060000","client_ie_version":"11.0.18362.1","staff_name":"tianqing","client_sys_space":"26262","group_tree_id":"4afde976be0080a1","collect_time":1617096882495,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","gid":"0","client_report_ip":"192.168.217.137","client_nic_list":[],"client_os":0,"client_name":"DESKTOP-3162Q7H","auth_node_id":"2701865912092360865,4b46d5527c0000a885060000","client_mac":"00-0C-29-14-90-32","path_level1":"全网计算机","path_level2":"testvbb","path3":"","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-03-30T08:42:31Z","path_level8":"","client_mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","path_level9":"","search_id":"2643739354052240311_100103_4afde976be0080a1_2701865912092360865","group_node_name":"全网计算机","client_os_version_release_id":"1909","syslog_topic":"process_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端 ID | “0545402- dbb47fcf82270fee5c7c3d4daded6379” |
| gid | string | 规则或进程组 ID | “0” |
| group_name | string | 规则或进程组名称 | “非系统文件” |
| permission | int | 操作 0: "拒绝, 1: "允许" | 0 |
| type | int | 类型 {3: "进程组", 2: "规则", 1: "非系统文件", 0: "系统文件"} | 1 |
| content | string | 规则或进程组描述 | 其他所有进程 |
| process_id | string | 进程id | “14688” |
| process_name | string | 进程名 | "chrome.exe" |
| staff_name | string | 使用用户名 | “tianqing” |
| ip | string | 终端通信 IPV4地址 | “10.95.27.102” |
| mac | string | 进程运行终端mac地址 | "00-0C-29-98-CA-00" |
| report_type | int | 告警类型 win{1: "进程违规运行", 2: "红名单进程保护，启动后被第三方尝试结束，客户端阻止时告警"，3：“红名单必须启动，启动失败告警”，4：正常日志告警} xc 5.进程行为监控 6.进程流量监控 7.进程性能监控 | 1 |
| action | int | 行为进程违规/进程红名单/合规进程：1；进程保护：2 | 2 |
| result | int | 客户端操作结果 1:成功，2：失败，3：阻止， 4：放行 | 1 |
| mode | int | 日志模式 1: "部署模式"，2: "防护模式" | 1 |
| path | string | 进程路径 | “D:\PROGRAMDAT A” |
| event_action | int | 事件动作： "未执行"：1 "拉起"：2 "执行"：3 "杀死"：4 "退出"：5 "发送"：6 "接收"：7 "CPU 告警"：8 "内存告警"：9 "硬盘空间告警"：10 | 1 |
| level | int | 日志风险级别严重：1报警：2关键：3错误：4警告：5注意：6 | 1 |
| event_result | int | 事件处理结果失败：-1成功：1 | 1 |
| event_detail | string | 事件详情 | |
| syslog_topic | string | 日志类型 | process_log |


#### 4.5.2 ssid 防护日志（ssid_log）

日志格式示例：

```json
{"client_domain":"","group_info":[{"node_type":0,"tree_id":"4afde976be0080a1","node_name":"testvbb","oid":"100103","node_id":"2701865912092360865"}],"client_info":{"report_ip":"192.168.217.137","os":0,"create_time":"2021-01-27T06:32:55Z","ip":"192.168.129.0","os_version":{"release_id":"1909","build_version":"10.0.18363","main":"Windows10","describe":"Professional"},"mid":"f0322eabcfae08dd138fa7af42614ed25f03cfdbc0a0d65aeef0c0b575dc493e","sys_space":"26262","core_number":4,"login_account":"vbb","action":"ccc","memory_size":4095,"update_time":"2021-03-25T08:02:25Z","ie_version":"11.0.18362.1","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-3162Q7H","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"protect_type":1,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8763344-22bf7c069ba34fd225ffbf178d46cbcf","asset_oid":2643739354052240311,"log_type":1,"client_state":0,"mac":"e0-9d-31-02-8c-2d","client_login_account":"vbb","client_create_time":"2021-01-27T06:32:55Z","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows10","create_time":1617096306,"path_level10":"","client_os_version_describe":"Professional","client_os_version_build_version":"10.0.18363","group_oid":"100103","client_memory_size":4095,"group_node_id":"4b46d5527c0000a885060000","client_ie_version":"11.0.18362.1","client_sys_space":"26262","ssid_name":"test","client_report_ip":"192.168.217.137","client_nic_list":[],"client_os":0,"client_name":"DESKTOP-3162Q7H","auth_node_id":"2701865912092360865,4b46d5527c0000a885060000","client_mac":"00-0C-29-14-90-32","path_level1":"全网计算机","path_level2":"testvbb","path3":"","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-03-30T08:42:31Z","path_level8":"","client_mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","path_level9":"","search_id":"2643739354052240311_100103_4afde976be0080a1_2701865912092360865","result":1,"group_node_name":"全网计算机","client_os_version_release_id":"1909","group_tree_id":"4afde976be0080a1","collect_time":1617096882495,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","syslog_topic":"ssid_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| protect_type | int | 1.网卡防护，2.ssid 管理 | 2 |
| log_type | int | 1.SSID 连接、2.热点创建、3. 多SSID 共用、4.有线无线共用、5.IP 地址修改 6 无线网卡禁用 7 修改 MAC 地址 | 4 |
| ssid_name | string | ssid 名称 | “禁止修改 ip” |
| mac | string | mac | “e0-9d-31-02-8c-2d” |
| action | string | 违规行为 | “终端创建 ssid： CCC” |
| result | int | 1.放行 2.阻止 | 1 |
| syslog_topic | string | 日志类型 | ssid_log |
| report_time | long | 发生时间 | 1666057717 |
| event_action | int | 事件动作 "监听"：1 "关闭"：2 "扫描"：3 "访问"：4 "修改"：5 "发送"：6 "接收"：7 "上传"：8 | 1 |
| level | int | 日志风险级别严重：1报警：2关键：3错误：4警告：5注意：6消息：7调试：8 | 1 |
| event_result | int | 事件处置结果失败：-1成功：1 | 1 |
| event_detail | string | 事件详情 | |


#### 4.5.3 能耗管理日志（energy_manage_log）

日志格式示例：

```json
{"client_domain":"","group_info":[{"node_type":0,"tree_id":"4afde976be0080a1","node_name":"testvbb","oid":"100103","node_id":"2701865912092360865"}],"client_info":{"report_ip":"192.168.217.137","os":0,"create_time":"2021-01-27T06:32:55Z","ip":"192.168.129.0","os_version":{"release_id":"1909","build_version":"10.0.18363","main":"Windows10","describe":"Professional"},"mid":"f0322eabcfae08dd138fa7af42614ed25f03cfdbc0a0d65aeef0c0b575dc493e","sys_space":"26262","core_number":4,"login_account":"vbb","mac":"00-0C-29-14-90-32","memory_size":4095,"update_time":"2021-03-25T08:02:25Z","ie_version":"11.0.18362.1","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-3162Q7H","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"alarm_category":1,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8763344-22bf7c069ba34fd225ffbf178d46cbcf","asset_oid":2643739354052240311,"client_os_version_main":"Windows10","create_time":1617096306,"path_level10":"","client_os_version_describe":"Professional","client_os_version_build_version":"10.0.18363","group_oid":"100103","client_memory_size":4095,"group_node_id":"4b46d5527c0000a885060000","client_ie_version":"11.0.18362.1","client_sys_space":"26262","group_tree_id":"4afde976be0080a1","collect_time":1617096882495,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","content":"终端超过264小时未关机,执行处置措施:仅提示","client_report_ip":"192.168.217.137","client_nic_list":[],"client_os":0,"client_name":"DESKTOP-3162Q7H","auth_node_id":"2701865912092360865,4b46d5527c0000a885060000","client_mac":"00-0C-29-14-90-32","path_level1":"全网计算机","path_level2":"testvbb","path3":"","path_level4":"","path_level5":"","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-03-30T08:42:31Z","path_level8":"","client_mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","path_level9":"","search_id":"2643739354052240311_100103_4afde976be0080a1_2701865912092360865","group_node_name":"全网计算机","client_os_version_release_id":"1909","alarm_type":1,"client_state":0,"client_login_account":"vbb","client_create_time":"2021-01-27T06:32:55Z","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\"]","syslog_topic":"energy_manage_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| alarm_category | int | 告警类别 1 节能管理 2性能监控 | 2 |
| alarm_type | int | 告警类型 1 长时间运行， 2定时关机， 3 空闲节能， 4工作时间外开机 5 CPU 告警 6内存告警 7 系统盘告警 | 1 |
| content | string | 详情 | “终端超过 69小时未关机,执行处置措施: 仅提示” |
| syslog_topic | string | 日志类型 | energy_manage_log |
| report_time | long | 发生时间 | 1666057717 |
| action | int | 事件动作： "CPU 告警"：1 "内存告警"：2 "硬盘空间告警"：3 "登录"：4 "注销"：5 "开机"：6 "关机"：7 "账号监测"：8 "启动":9 "关闭":10 "重启":11 "监测到":12 "修改"：13 "系统更新"：14 level int 日志风险级别： 1 严重：1 报警：2 关键：3 错误：4 警告：5 | 1 |
| handle | int | 事件处理方式审计：1阻断：2允许：3 | 1 |
| result | int | 事件处置结果失败：-1成功：1 | |


#### 4.5.4 违规外联日志(net_out_log)

日志格式示例：

```json
{"client_domain":"","is_down":0,"group_info":[{"node_type":0,"tree_id":"4afde976be0080a1","node_name":"全网计算机","oid":"100103","node_id":"root"}],"client_info":{"report_ip":"10.95.89.3","os":0,"create_time":"2021-03-30T08:32:29Z","ip":"192.168.129.0","os_version":{"release_id":"1909","build_version":"10.0.18363","main":"Windows10","describe":"Enterprise"},"mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","sys_space":"39773","core_number":4,"login_account":"test","mac":"00-0C-29-93-93-51","memory_size":3071,"update_time":"2021-03-30T08:42:31Z","ie_version":"11.0.18362.1","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-OPCF5JG","os_bit":0,"nic_list":[],"report_ipv6":"","state":0,"activation":true,"system_language":"2052"},"client_activation":"1","client_core_number":4,"group_node_type":"0","client_os_bit":0,"asset_id":100103,"net_out_ip":"36.112.17.98","client_id":"4876510-a67f5c662e3c6ded75857a008017d960","asset_oid":2643739354052240311,"client_state":0,"client_login_account":"test","client_create_time":"2021-03-30T08:32:29Z","client_ip":"192.168.129.0","group_node_path":"[]","client_os_version_main":"Windows10","create_time":1617094697,"path_level10":"","tracert":"到目的主机[36.112.17.98]的路由\r\n10.95.89.1\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n跟踪完成\r\n","outreach_address":"baidu.com","client_os_version_describe":"Enterprise","client_os_version_build_version":"10.0.18363","group_oid":"100103","client_memory_size":3071,"group_node_id":"2701865912092360865","client_ie_version":"11.0.18362.1","client_sys_space":"39773","group_tree_id":"4afde976be0080a1","collect_time":1617095863193,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","client_report_ip":"10.95.89.3","client_nic_list":[],"client_os":0,"client_name":"DESKTOP-OPCF5JG","auth_node_id":"2701865912092360865","client_mac":"00-0C-29-93-93-51","path_level1":"全网计算机","path_level2":"全网计算机(本级)","path_level3":"","path_level4":"","path_level5":"","is_ok":0,"path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-03-30T08:42:31Z","path_level8":"","client_mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","path_level9":"","search_id":"2643739354052240311_100103_4afde976be0080a1_2701865912092360865","is_vpn":0,"group_node_name":"全网计算机","client_os_version_release_id":"1909","syslog_topic":"net_out_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| net_out_ip | string | 出口ip | ”10.41.4.16“ |
| is_vpn | int | 是否vpn，0 不是 1 是 | 0 |
| is_ok | int | 出口是否合规，0 不是 1是 | 0 |
| tracert | string | tracert路径 | “到目的主机 [49.7.51.5]的路由 10.95.110.1” |
| outreach_address | string | 外联地址 | baidu.com |
| is_down | int | 早期版本，已废弃 | |
| syslog_topic | string | 日志类型 | net_out_log |


#### 4.5.5 外设管控日志（external_device_alarm）

日志格式示例：

```json
{"client_domain":"","group_info":[{"node_type":0,"tree_id":"4afde976be0080a1","node_name":"testvbb","oid":"100103","node_id":"2701865912092360865"}],"client_info":{"report_ip":"192.168.217.137","os":0,"create_time":"2021-01-27T06:32:55Z","ip":"192.168.129.0","os_version":{"release_id":"1909","build_version":"10.0.18363","main":"Windows10","describe":"Professional"},"mid":"f0322eabcfae08dd138fa7af42614ed25f03cfdbc0a0d65aeef0c0b575dc493e","sys_space":"26262","core_number":4,"login_account":"vbb","mac":"00-0C-29-14-90-32","memory_size":4095,"update_time":"2021-03-25T08:02:25Z","ie_version":"11.0.18362.1","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-3162Q7H","os_bit":1,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"client_activation":"0","client_core_number":4,"alarm_type":1,"group_node_type":"0","client_os_bit":1,"asset_id":100103,"client_id":"8763344-22bf7c069ba34fd225ffbf178d46cbcf","asset_oid":2643739354052240311,"result":1,"client_state":0,"client_login_account":"vbb","client_create_time":"2021-01-27T06:32:55Z","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\"]","client_os_version_main":"Windows10","create_time":1617096306,"path_level10":"","client_os_version_describe":"Professional","client_os_version_build_version":"10.0.18363","group_oid":"100103","client_memory_size":4095,"group_node_id":"4b46d5527c0000a885060000","client_ie_version":"11.0.18362.1","client_sys_space":"26262","group_tree_id":"4afde976be0080a1","collect_time":1617096882495,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","rule":"test","pid":"2134","client_report_ip":"192.168.217.137","client_nic_list":[],"client_os":0,"client_name":"DESKTOP-3162Q7H","auth_node_id":"2701865912092360865,4b46d5527c0000a885060000","client_mac":"00-0C-29-14-90-32","path_level1":"全网计算机","path_level2":"testvbb","path3":"","path_level4":"","path_level5":"","vid":"12738","path_level6":"","client_system_language":"2052","path_level7":"","client_update_time":"2021-03-30T08:42:31Z","path_level8":"","client_mid":"528508437965878141b543b1b59d4dd5c2241c8b0e61973d4cab6cb35dabe4ab","path_level9":"","search_id":"2643739354052240311_100103_4afde976be0080a1_2701865912092360865","group_node_name":"全网计算机","client_os_version_release_id":"1929","name":"MULTI FLASH READERUSB DEVICE","guid":"{4D36E967-E325-11CE-BFC1-08002BE10318}","device_instance_path":"VID_413C&PID_8197","syslog_topic":"external_device_alarm"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| rule | string | 规则名称 | ”U盘管控“ |
| alarm_type | int | 告警类型 1接口控制, 2光驱控制，3设备告警， | 3 |
| name | string | 接入设备名称 | “MULTI FLASH READER USB DEVICE” |
| guid | string | 设备类型 | ”{4D36E967-E325- 11CE-BFC1- 08002BE10318}“ |
| device_instance_path | string | 设备实例路径 | ”VID_413C&PID_8197“ |
| pid | string | 设备pid | ”2134“ |
| vid | string | 设备vid | ”5678“ |
| result | int | 处理结果 0阻止，1 放行 | 0 |
| syslog_topic | string | 日志类型 | external_device_alarm |



#### 4.5.6 远程协助日志（remote_assistance_log）

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2811278348364284476"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl"},"mid":"1909aacaa9d3411b9237145b0bada7ee","client_type":"win","core_number":2,"mac":"00-0C-29-65-F1-53","update_time":"2023-03-29T02:54:37Z","ipv6":"","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1HomeBasic","arch":1,"version":{"kernel_version":"7601:Service Pack1","version":"6.1"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.239.134","create_time":"2023-03-21T10:08:18Z","os":0,"ip":"172.24.28.235","os_version":{"release_id":"6.1","build_version":"7601:Service Pack 1","main":"Windows 7SP1","describe":"HomeBasic"},"sys_space":"44817","login_account":"zhangpeng15","memory_size":2047,"domain":"","name":"WIN-UMAG4B1GGKV","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4e1d5f6ab000000f","node_name":"hy","oid":"2811278348364284476","node_id":"2814380010620583951"}],"client_activation":"0","client_core_number":2,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","remote_result":1,"client_os_bit":0,"asset_id":2811278348364284476,"client_type":"win","client_id":"8424338-de7f6819c3625af3402bd64422d1400a","asset_oid":2715651939760080161,"remote_initiator":0,"remote_time":51,"client_tos_dist":"Windows 7 SP1HomeBasic","client_state":0,"user_info":null,"client_login_account":"zhangpeng15","client_tos_os":1,"client_create_time":"2023-03-21T10:08:18Z","client_ip":"172.24.28.235","group_node_path":"[\"全网计算机\",\"hy\"]","user_source_factor_id":null,"client_os_version_main":"Windows 7SP1","user_email":null,"create_time":1680058803,"path_level10":"","client_os_version_describe":"HomeBasic","client_os_version_build_version":"7601:Service Pack1","user_create_time":null,"client_memory_size":2047,"group_oid":"2811278348364284476","user_user_name":null,"group_node_id":"4e33ecfae200000f","client_ie_version":"8.0.7601.17514","client_tos_version":"6.1","login_user":null,"user_id":null,"terminal_confirm":1,"user_real_name":null,"client_sys_space":"44817","collect_time":1680058808911,"group_tree_id":"4e1d5f6ab000000f","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","user_state":null,"user_third_id":null,"client_nic_list":"[]","client_report_ip":"192.168.239.134","client_os":0,"user_source_factor_name":null,"client_name":"WIN-UMAG4B1GGKV","user_update_time":null,"auth_node_id":"2814380010620583951,4e33ecfae200000f","client_mac":"00-0C-29-65-F1-53","user_group_info":null,"client_tos_arch":1,"path_level1":"全网计算机","path_level2":"hy","remote_reason":"ceshi","path_level3":"hy","path_level4":"hy(本级)","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-03-29T02:54:37Z","path_level7":"","client_mid":"1909aacaa9d3411b9237145b0bada7ee","path_level8":"","path_level9":"","search_id":"2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951_4e33ecfae200000f","params_id":"4e3bdc5fb000001f00100000","client_os_version_release_id":"6.1","group_node_name":"hy","user_group_names":null,"admin_name":"admin","user_group_id":null,"syslog_topic":"remote_assistance_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | |
| params_id | string | 远程协助id | |
| remote_initiator | int | 远程控制发起方 0 管理员发起 1 终端发起 | |
| admin_name | string | 管理员账号名称 | |
| terminal_confirm | int | 终端确认 1 需要 0 不需要 | |
| remote_reason | string | 远程原因 | |
| remote_time | int64 | 远程时间(远程时长，总共耗时) 单位为S | |
| remote_result | int | 远程结果 1 成功 2 失败 | |
| syslog_topic | string | 日志类型 | remote_assistance_log |


#### 4.5.7 远程文件传输日志(remote_assistance_file_transfer)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2811278348364284476"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl"},"mid":"1909aacaa9d3411b9237145b0bada7ee","client_type":"win","core_number":2,"mac":"00-0C-29-65-F1-53","update_time":"2023-03-29T02:54:37Z","ipv6":"","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1HomeBasic","arch":1,"version":{"kernel_version":"7601:Service Pack1","version":"6.1"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.239.134","create_time":"2023-03-21T10:08:18Z","os":0,"ip":"172.24.28.235","os_version":{"release_id":"6.1","build_version":"7601:Service Pack 1","main":"Windows 7SP1","describe":"HomeBasic"},"sys_space":"44817","login_account":"zhangpeng15","memory_size":2047,"domain":"","name":"WIN-UMAG4B1GGKV","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4e1d5f6ab000000f","node_name":"hy","oid":"2811278348364284476","node_id":"2814380010620583951"}],"client_activation":"0","client_core_number":2,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":0,"asset_id":2811278348364284476,"client_type":"win","client_id":"8424338-de7f6819c3625af3402bd64422d1400a","asset_oid":2715651939760080161,"remote_initiator":0,"file_transfer_result":1,"client_tos_dist":"Windows 7 SP1HomeBasic","client_state":0,"user_info":null,"client_login_account":"zhangpeng15","client_tos_os":1,"client_create_time":"2023-03-21T10:08:18Z","client_ip":"172.24.28.235","group_node_path":"[\"全网计算机\",\"hy\"]","user_source_factor_id":null,"client_os_version_main":"Windows 7SP1","user_email":null,"create_time":1680060687,"path_level10":"","client_os_version_describe":"HomeBasic","client_os_version_build_version":"7601:Service Pack1","user_create_time":null,"client_memory_size":2047,"group_oid":"2811278348364284476","user_user_name":null,"group_node_id":"4e33ecfae200000f","client_ie_version":"8.0.7601.17514","client_tos_version":"6.1","login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"44817","collect_time":1680060692953,"group_tree_id":"4e1d5f6ab000000f","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","user_state":null,"user_third_id":null,"client_nic_list":"[]","client_report_ip":"192.168.239.134","client_os":0,"user_source_factor_name":null,"client_name":"WIN-UMAG4B1GGKV","user_update_time":null,"auth_node_id":"2814380010620583951,4e33ecfae200000f","client_mac":"00-0C-29-65-F1-53","user_group_info":null,"client_tos_arch":1,"file_name":"MirrorDriver.7z","file_transfer_direction":1,"path_level1":"全网计算机","path_level2":"hy","path_level3":"hy","path_level4":"hy(本级)","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-03-29T02:54:37Z","path_level7":"","client_mid":"1909aacaa9d3411b9237145b0bada7ee","file_size":348857,"path_level8":"","path_level9":"","search_id":"2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951_4e33ecfae200000f","params_id":"4e3be01ab600001f00100000","client_os_version_release_id":"6.1","group_node_name":"hy","user_group_names":null,"admin_name":"admin","user_group_id":null,"syslog_topic":"remote_assistance_file_transfer"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | |
| params_id | string | 远程协助id | |
| remote_initiator | int | 远程控制发起方 0 管理员发起 1 终端发起 | |
| admin_name | string | 管理员账号名称 | |
| file_transfer_directionirection |  | file_transfer_d | int 文件传输操作方式 1 发送 2接收 3删除 4 重命名 5 新建文件夹 |
| file_name | string | 文件名 | |
| file_size | int64 | 文件大小 单位为M | |
| file_transfer_result | int | 文件传输结果 1 成功 2 失败 3 停止 | |
| syslog_topic | string | 日志类型 | remote_assistance_file_transfer |



### 4.6 移动存储


#### 4.6.1 客户端日志（mobile_storage_client_log）

日志格式示例：

```json
{"client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2829583269534630734"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.1lzq-la9x-d93l-ss6u"},"mid":"89745fb62044ab0998d5b5dc35c146666558854ff74696037e553f75722bb49c","client_type":"win","core_number":2,"mac":"00-0C-29-90-18-25","update_time":"2024-06-25T11:49:15Z","ipv6":"","ie_version":"11.0.17134.1","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 10 CMGEEnterpriseG","arch":2,"version":{"kernel_version":"17134.1","version":"1803"}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"192.168.65.193","create_time":"2024-06-25T11:49:14Z","os":0,"asset_version":{"update_time":"2024-06-25T11:49:15Z","peripheral_devices_version":"2024.01.09.1807","create_time":"2024-06-25T11:49:14Z","software_library_version":"2024.06.18.1256","virus_bd_version":"2024.04.15.1001","delete_at":"1970-01-01T00:00:00Z","virus_version":"2024.06.16.3001","patch_version":"2024.06.12.1000","main_program_version":"10.7.0.2400"},"ip":"10.91.160.77","os_version":{"release_id":"1803","build_version":"17134.1","main":"Windows 10CMGE","describe":"EnterpriseG"},"sys_space":"47017","login_account":"hepingping","memory_size":4095,"domain":"","name":"1803-HPP","nic_list":[],"activation":false,"online_info":{"last_time":"2024-06-25T11:49:44.006350Z","is_online":true,"state":0}},"group_info":[{"node_type":0,"tree_id":"500ed8e3880038cb","node_name":"全网终端","oid":"2829583269534630734","node_id":"500ed8e3880038cb"}],"client_activation":"0","is_roam":1,"client_core_number":2,"user_mobile_phone_country_code":null,"client_os_bit":1,"asset_id":2829583269534630734,"vid":"8644","number":null,"is_register":0,"client_state":0,"client_login_account":"hepingping","supplier":null,"usb_type":1,"client_create_time":"2024-06-25T11:49:14Z","client_os_version_main":"Windows 10CMGE","device_id":"02520700000002F2","client_os_version_describe":"EnterpriseG","client_os_version_build_version":"17134.1","user_create_time":null,"is_intranet":0,"operation_time":0,"login_user":null,"user_id":null,"collect_time":1719316318044,"detail":null,"group_tree_id":"500ed8e3880038cb","eid":"A1F9AC568FFC4201A83EA9A730F27405","user_name":"测试1","log_report_type":2,"client_computer_working_group":"WORKGROUP","capacity":3820,"user_state":null,"result":1,"log_type":3,"client_report_ip":"192.168.65.193","client_os":0,"label_name":"全部分类","auth_node_id":"2884393322246322379","client_mac":"00-0C-29-90-18-25","user_group_info":null,"client_tos_arch":2,"path_level1":"全网终端","path_level2":"全网终端","path_level3":"全网终端(本级)","path_level4":"","path_level5":"","path_level6":"","path_level7":"","client_mid":"89745fb62044ab0998d5b5dc35c146666558854ff74696037e553f75722bb49c","path_level8":"","path_level9":"","client_os_version_release_id":"1803","user_group_names":null,"admin_name":null,"client_domain":"","user_mobile_phone_number":null,"user_source_factor":null,"group_node_type":"0","pid":"800D","source":null,"client_type":"win","client_id":"1081345-ed1bfb91b89c2711811bc0606e532f28","asset_oid":2715651939760080161,"client_tos_dist":"Windows 10 CMGEEnterpriseG","out_valid_day":4294967294999,"user_info":null,"client_tos_os":1,"client_ip":"10.91.160.77","group_node_path":"[\"全网终端\"]","user_source_factor_id":null,"user_email":null,"create_time":1719316315,"path_level10":"","out_valid_max_times":-1,"client_memory_size":4095,"group_oid":"2829583269534630734","user_user_name":null,"server_id":"3fa8b97a1d12a42","group_node_id":"2884393322246322379","client_ie_version":"11.0.17134.1","user_number":null,"client_tos_version":"1803","usb_status":1,"user_real_name":null,"client_sys_space":"47017","name":"usb_flash_disk","client_report_ipv6":"","destination":null,"user_third_id":null,"client_nic_list":"[]","user_source_factor_name":null,"client_name":"1803-HPP","user_update_time":null,"client_system_language":"zh-JT","client_update_time":"2024-06-25T11:49:15Z","out_permission":2,"search_id":"2715651939760080161_2829583269534630734_500ed8e3880038cb_2884393322246322379","group_node_name":"全网终端","user_group_id":null,"syslog_topic":"mobile_storage_client_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | “3498682- 9e08ee2b58cab4fb79e 2c7c3868b656d” |
| eid | string | 设备唯一 ID | “ss4f23” |
| number | string | 设备编号 | "daddkf333" |
| f | string | 设备名称 | "sddaa" |
| usb_type | int | U盘类型 1 普通U盘 2 加密 U 盘 3 安全U盘 | 1 |
| usb_status | int | U盘状态 1 正常 2 停用 3 删除 4 取消 5 未注册 | 1 |
| log_report_type | int | 日志上报类型 1 终端U盘插拔日志 2 终端申请日志 3 终端安全 U盘文件操作日志 | 1 |
| supplier | string | 供应商 | "kingsdun" |
| pid | string | pid | "1333222" |
| vid | string | vid | "12344422" |
| server_id | string | 服务器 ID | "133344" |
| is_register | int | 是否注册 0 未注册 1 已注册 | 1 |
| user_name | string | 用户名 | "张三" |
| capacity | int | 容量(单位：G) | 16 |
| is_roam | int | 是否漫游 0 否 1 是 | 1 |
| out_permission | int | 外出权限 0 无权限 1 禁止 2读写 3 只写 4 只读 | 1 |
| is_intranet | int | 是否内网，0 不是，1 是 | 1 |
| detail | string | 详情 | “详情” |
| label_name | string | 标签名称 | “默认” |
| log_type | int | 日志类型 1 设备插入 2 设备拔出 (1，2是对应的 log_report_type位 1的情形) 3 注册 4 取消注册 5密码重置 6 U盘停用 7 U盘启用 8 外出权限设置 9 内网有效期设置 10 删除 11授权申请 (3，4，5，6，7，8， 9，10，11对应的 log_report_type为 2的情形) 12 导入文件 13 创建目录 14 导入目录 15 导出文件 16导出目录 17 复制文件 18复制目录 19 移动文件 20 移动目录 21 删除文件 22 删除 | 1 |
| device_id | string | 设备 ID | “123422” |
| out_valid_day | int64 | 外出有效期(时间戳） | 1617347926 |
| result | int | 结果 1 成功 0 失败 | 1 |
| user_number | string | 工号 | “455” |
| operation_time | int64 | 文件操作时间 | 1617347926 |
| source | string | 文件操作源 | “aa” |
| destination | string | 文件操作目的 | "bb" |
| syslog_topic | string | 日志类型 | mobile_storage_client |


#### 4.6.2 web 端日志（mobile_storage_web_log）

日志格式示例：

```json
{"client_info":null,"group_info":null,"is_roam":1,"pid":"1201","asset_id":2829583269534630734,"client_type":null,"vid":"1BF8","asset_oid":2715651939760080161,"number":null,"client_tos_dist":null,"out_valid_day":-1,"user_info":null,"register_node_name":"全部分类","usb_type":3,"client_tos_os":null,"create_time":1719365885,"device_id":"2106020100000015","register_node_id":"2715651939760080161_2829583269534630734_2884393322246322379","path_level10":null,"out_valid_max_times":0,"server_id":"3fa8b97a1d12a42","user_number":null,"client_tos_version":null,"usb_status":1,"login_user":null,"name":"securedisk","collect_time":1719365888070,"register_node_path":"[\"2715651939760080161_2829583269534630734_2884393322246322379\"]","eid":"2106020100000015","user_name":"111","log_report_type":1,"capacity":7168,"result":1,"log_type":3,"client_nic_list":null,"label_name":"全部分类","auth_node_id":null,"client_tos_arch":null,"user_group_info":null,"path_level1":null,"path_level2":null,"path_level3":null,"path_level4":null,"path_level5":null,"path_level6":null,"path_level7":null,"path_level8":null,"out_permission":1,"search_id":null,"path_level9":null,"admin_name":"admin","syslog_topic":"mobile_storage_web_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| register_node_idid |  | register_node_ | string 注册U盘的分组 ID “2643739354052240311_100101_2670429849985778082 ” |
| register_node_nameregister_node_pathpath | string | 注册U盘的分组name register_node_ | “test” array 节点路径 [2643739354052240311_100101_2670429849985778082, 2643739354052240311_100101_4a52bf25540000a 884890000] |
| eid | string | 设备唯一 ID | “ss4f23” |
| number | string | 设备编号 | "daddkf333" |
| name | string | 设备名称 | "sddaa" |
| usb_type | int | U盘类型 1 普通U盘 2 加密 U盘 3 安全U盘 | 1 |
| usb_status | int | U盘状态 1 正常 2 停用 3 删除 4 取消 5 未注册 | 1 |
| log_report_type | int | 日志上报类型 1 web端U盘操作日志 2 web 端审批日志 | 1 |
| pid | string | pid | "1333222" |
| vid | string | vid | "12344422" |
| server_id | string | 服务器 ID | "133344" |
| user_name | string | 用户名 | "张三" |
| capacity | int | 容量(单位：G) | 16 |
| is_roam | int | 是否漫游 0 否 1 是 | 1 |
| out_permission | int | 外出权限 0 无权限 1 禁止 2读写 3只写 4 只读 | 1 |
| label_name | string | 标签名称 | “默认” |
| log_type | int | 日志类型 3 注册 4 取消注册 5 密码重置 6 U盘停用 7 U盘启用 8 外出权限设置 9 内网有效期设置 10 删除 11 授权申请 12 重置密码 | 3 |
| admin_name | string | 管理员名称 | "张三" |
| device_id | string | 设备 ID | “123422” |
| out_valid_day | int64 | 外出有效期(时间戳） | 1617347926 |
| result | int | 结果 1 成功 0 失败 | 1 |
| user_number | string | 工号 | “455” |
| syslog_topic | string | 日志类型 | mobile_storage_web |


### 4.7 DLP 数据防泄漏


#### 4.7.1 数据防泄漏（data_leakage_prevent）

日志格式示例：

```json
{"client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2643739354052240311","id":"100103"},"id":"skylar_console_id"},"id":"center"},"mid":"3ebaa0ff72bb214ce1989d46760962bfab3c1c8fa2aa2133a5296dab6eb69254","client_type":"win","core_number":4,"mac":"00-50-56-80-0B-BB","update_time":"2021-07-26T02:39:26Z","ie_version":"11.0.19041.1","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 10 ProfessionalWorkstation","arch":2,"version":{"kernel_version":"10.0.19042","version":"2009"}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-CN","report_ip":"10.41.0.236","os":0,"create_time":"2021-07-24T13:07:01Z","ip":"192.168.129.0","os_version":{"release_id":"2009","build_version":"10.0.19042","main":"Windows 10","describe":"ProfessionalWorkstation"},"sys_space":"9646","login_account":"test","memory_size":4095,"domain":"","name":"DESKTOP-N218D14","nic_list":[],"activation":true},"group_info":[{"node_type":0,"tree_id":"4bb34d47ce00859e","node_name":"txx1","oid":"100103","node_id":"2727394272251774366"}],"client_activation":"1","client_core_number":4,"client_os_bit":1,"asset_id":100103,"client_state":0,"client_login_account":"test","client_create_time":"2021-07-24T13:07:01Z","file_md5s":["e86aa2057df1efa42c7322bf470e8e98"],"channelitem_id":17,"client_os_version_main":"Windows 10","client_os_version_describe":"ProfessionalWorkstation","client_os_version_build_version":"10.0.19042","dest_ip":"10.41.0.211","source_ext":{},"collect_time":1627271672115,"group_tree_id":"4bb34d47ce00859e","channel_id":1,"matchrule_contents":["{\n \"rule_name\": \"33\",\n \"type\": \"KEYWORD\"\n} "],"file_names":["PlyJson.json"],"cachet":[],"client_computer_working_group":"WORKGROUP","client_report_ip":"10.41.0.236","client_os":0,"timestamp":1627271668000,"auth_node_id":"2727394272251774366,4bbc65f2da00986f","client_mac":"00-50-56-80-0B-BB","client_tos_arch":2,"path_level1":"全网计算机","path_level2":"txx1","path_level3":"txx1","path_level4":"txx1(本级)","path_level5":"","path_level6":"","path_level7":"","client_mid":"3ebaa0ff72bb214ce1989d46760962bfab3c1c8fa2aa2133a5296dab6eb69254","path_level8":"","path_level9":"","event_id":"25766f641e2d41f495353661f203b121","client_os_version_release_id":"2009","file_postions":["C:\\ProgramData\\dlptemp\\st126C.tmp\\PlyJson.json"],"matchrule_number":[1,1],"client_domain":"","group_node_type":"0","client_type":"win","client_id":"6700677-fc1c5f7c25470ce8eb290736197d6990","asset_oid":2643739354052240311,"client_tos_dist":"Windows 10 ProfessionalWorkstation","dest_ext":{"dest_file":"\\\\10.41.0.211\\test\\2\\PlyJson.json"},"client_tos_os":1,"details":"[[\"{\\n \\\"roo...eyword\\\": \\\"\",\"啥啥啥\",\"\\\",\\n ... }\\n }\\n}\",\"{\\n \\\"roo...eyword\\\": \\\"\",\"生涯规划\",\"\\\",\\n ... }\\n}\\n}\"]]","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\",\"txx1\"]","file_download_urls":["2730108830481421308"],"create_time":1627271668,"path_level10":"","client_memory_size":4095,"group_oid":"100103","group_node_id":"4bbc65f2da00986f","client_ie_version":"11.0.19041.1","client_tos_version":"2009","client_sys_space":"9646","cachet_count":0,"opt_flag":3,"file_sizes":[3436],"client_report_ipv6":"","hit_number":2,"severity_weight":0,"client_nic_list":"[]","client_name":"DESKTOP-N218D14","severity":0,"severity_name":"公开","matchrule_name":["888"],"client_system_language":"zh-CN","client_update_time":"2021-07-26T02:39:26Z","search_id":"2643739354052240311_100103_4bb34d47ce00859e_2727394272251774366_4bbc65f2da00986f","group_node_name":"txx1","event_time":1627271668,"syslog_topic":"data_leakage_prevent"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端在组织内的唯一标识 | "6700677- fc1c5f7c25470ce8eb290736197d6990" |
| event_id | string | edlp 事件唯一 ID | "25766f641e2d41f495353661f203b121" |
| event_time | int64 | 事件产生时间 | 1627271668 |
| create_time | int64 | 时间戳（19位精确到纳秒） | 1627271668 |
| channel_id | int | 通道 1：网络通道 2：终端通道 3：即时消息 4：其他通道 | 1 |
| channelitem_id | int | 子通道 11：HTTP、12：HTTPS、 13：FTP、14：FTPS、15： SMTP、16：SMTPS、17：共 | 17 |
| opt_flag | int | 处置方式 0：未知 1：审计 2：审计告警 3：阻止 4：用户确认后阻断 5：用户确认后放行 6：确认超时后阻断 | 3 |
| source_ext | string | 源信息扩展 jsonstrfrom_email(string)：发件邮箱 app_account(string)：应用账号 app_nickname(string)：昵称 | {} |
| dest_ip | string | 目标 IP | "10.41.0.211" |
| dest_ext | string | 目标信息扩展 jsonstr sendto_email(string)：收件邮箱 copyto_email(string)：抄送邮箱 bindto_email(string)：密送邮箱 dest_port(int64)：目标端口 dest_file(string)：目标文件 printing_machine(string)：打印机 dest_url(string)：目标 URLapp_account(string)：应用账号 app_nickname(string)：昵称 | {"dest_file":"\\\\10.41. 0.211\\test\\2\\PlyJson. json"} |
| severity | int | 内容级别（3.0密级） | 0 |
| severity_name | string | 内容级别名称 | "\u516c\u5f00" |
| severity_weight | int | 内容级别权重 | 0 |
| matchrule_name | array( string) | 命中规则名称 | ["888"] |
| hit_numbermatchrule_contenttent | int | 命中总计 matchrule_con | 2 array( string) 命中规则内容(为字符串数组， 字符串暂时未jsonString) ["{\n \"rule_name\": \"33\",\n \"type\": \"KEYWORD\"\n} "] |
| matchrule_number | array( int64) | 各规则命中次数 | [1,1] |
| file_names | array( string) | 文件名称 | ["PlyJson.json"], |
| file_sizes | array( int64) | 文件大小 单位：B | [3436] |
| file_md5s | array( string) | 文件MD5 | ["e86aa2057df1efa42c 7322bf470e8e98"] |
| file_download_urls | array( string) | 文件下载路径注意：不能出现file_names 里有值但是file_download_urls 里没有的情况文件值及代表含义： '-1': 不上传 '0': 上传失败 ‘2633739354’: 上传成功，文件 fileId | "2730108830481421308" |
| details | string | 命中详情（为字符串数组，字符串暂时未ArrayString） | "[[\"{\\n \\\"roo...eyword\\\": \\\"\",\"\u5565\u5565\ u5565\",\"\\\",\\n ... }\\ n }\\n}\",\"{\\n \\\"roo...eyword\\\": \\\"\",\"\u751f\u6daf\u 89c4\u5212\",\"\\\",\\n ... }\\n }\\n}\"]]" |
| cachet | array( | 图片路径 | [] |
| cachet_count | int | 公章图片个数 | 0 |
| syslog_topic | string | 日志类型 | data_leakage_prevent |


### 4.8 EDR 原始数据


#### 4.8.1 进程事件（process_details）

日志格式示例:

```json
{"process_root_guid":"3d290cc03cf7099bdac57ebb554af0e1","process_sha1":"010db07461e45b41c886192df6fd425ba8d42d82","process_parent_internal_name":"services.exe","event_date_creation":1667360878404,"asset_id":"2742447030210135371","type":"process_details","uuid":"B5C37247-E45B-4755-B539-CF37B1E0CE97","client_id":"7124474-ba10e62a6bd42134944723ff7892c010","process_parent_id":"956","asset_oid":"2715651939760080161","event_type":"process_terminate","process_guid":"baf1898265fcb500a36bbb1bef0c9472","process_name":"svchost.exe","process_copyright":null,"process_terminate_time":1667360878404,"group_name":"mingliang","ip":"10.91.234.93","process_parent_guid":"6032be8dc12e12a349fece655bd3a4d5","process_command_line":"C:\\Windows\\system32\\svchost.exe -k netsvcs -p -swuauserv","process_md5":"f586835082f632dc8d9404d83bc16316","process_path":"C:\\Windows\\system32\\svchost.exe","custom_group_paths":null,"process_parent_name":"services.exe","process_integrity_level":"System","process_parent_command_line":"C:\\Windows\\system32\\services.exe","process_create_time":0,"process_id":"19724","gid":"4d809da74c0001a0","process_pparent_command_line":"wininit.exe","user_logon_id":"S-1-5-18","process_root_id":"880","process_parent_path":"C:\\Windows\\System32\\services.exe","process_product":"Microsoft® Windows® Operating System","process_version":"10.0.19041.546 (WinBuild.160101.0800)","mid":"82e6d99f72c722f5fbda7c44e78c7d79399d9c5a7d18b0af11899d0c22891fcb","process_parent_original_name":"services.exe","process_user":"NT AUTHORITY\\SYSTEM","process_pparent_path":"C:\\Windows\\System32\\wininit.exe","mac":"1C-69-7A-51-9F-62","process_pparent_name":"wininit.exe","process_original_name":"svchost.exe","process_sign":"Microsoft Windows Publisher","process_company":"Microsoft Corporation","timestamp":1667360878439,"computer_name":"A021053-PC","report_ip":"10.91.234.93","process_parent_sign":"Microsoft Windows Publisher","process_description":"Host Process for Windows Services","process_internal_name":"svchost.exe","process_current_directory":"C:\\Windows\\system32","user_session_id":"0"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc8c3615400935b" |
| group_name | string | 终端分组 | "\u96c6\u7fa4\u7248\ u56de\u5f52\u6d4b\u8bd5" |
| mid | string | 终端唯一标志 | "4ad30dcf87507b0a5dfdcbded477325a291086aaa4ee27301a16d5db84299aed" |
| mac | string | MAC 地址 | "00-50-56-8B-03-CE" |
| computer_name | string | 计算机名称 | "2-4138ea799ca84" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.91.208.149" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627873007750 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "6658956- 51fe26851e5c0c04e56d9ae0da7751dd" |
| process_internal_name | string | 内部名称 | "net1.exe" |
| process_name | string | 进程名称 | "net1.exe" |
| process_path | string | 进程路径 | "C:\WINDOWS\system32\net1.exe" |
| process_id | string | 进程 ID | "2992" |
| process_guid | string | 进程GUID | "7919d7954f649aa416bb00aad4598ea0" |
| process_copyright | string | 版权信息 | "© MicrosoftCorporation. All rightsreserved." |
| process_user | string | 进程用户名称 | "2- 4138EA799CA84\Administrator" |
| process_sign | string | 进程签名 | "Microsoft WindowsComponent Publisher" |
| process_create_time | long | 进程创建时间 | 1627873001218 |
| process_terminate_time | long | 进程退出时间 | 0 |
| event_date_creation | long | 事件创建时间 | 1627873001312 |
| process_md5 | string | 进程MD5 | "40791d6fda39fa15ac 70e9fc9153adbb" |
| process_sha1 | string | 进程SHA1 | "1918d54db2190e7a9 |
| process_command_line | string | 进程命令行 | "net1 start WZCSVC" |
| process_version | string | 文件版本 | "5.1.2600.5512 (xpsp.080413-2113)" |
| process_description | string | 文件描述 | "Net Command" |
| process_product | string | 产品名称 | "Microsoft® Windows® OperatingSystem" |
| process_company | string | 公司信息 | "MicrosoftCorporation" |
| process_original_name | string | 进程原始文件名 | "net1.exe" |
| process_current_directory | string | 当前工作目录 | "C:\WINDOWS\system32" |
| user_logon_id | string | 登录用户 ID | "S-1-5-21- 1343024091- 362288127- 1801674531-500" |
| process_parent_internal_name | string | 父进程内部名称 | "net.exe" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft WindowsComponent Publisher" |
| process_parent_original_na | string | 父进程原始文件名 | "net.exe" |
| process_parent_name | string | 父进程名称 | "net.exe" |
| process_pparent_name | string | 父父进程名称 | "TQClient.exe" |
| process_pparent_path | string | 父父进程路径 | "C:\ProgramFiles\Qianxin\Tianqing\TQClient.exe" |
| process_pparent_command_line | string | 父父进程命令行 | ""C:\ProgramFiles\Qianxin\Tianqing\TQClient.exe" /runmode=uworker0" |
| user_session_id | long | 用户SessionID | "0" |
| process_integrity_level | string | 进程级别 | null |
| process_parent_guid | string | 父进程GUID | "f5cd107c61b09a8fc0d84ba28d10f26b" |
| process_parent_id | string | 父进程PID | "2440" |
| process_parent_path | string | 父进程路径 | "C:\WINDOWS\system32\net.exe" |
| process_parent_command_line | string | 父进程命令行 | "net start WZCSVC" |
| process_root_id | string | 根进程id | "2440" |
| process_root_ | string | 根进程guid | "f5cd107c61b09a8fc0 |


guid d84ba28d10f26b"
event_type string 操作类型 "process_creation"
process_creation（进程创
建）
process_terminate（进程退
出）

#### 4.8.2 IP 访问（ip_access）

日志格式示例:

```json
{"process_id":"4504","src_host_name":"unknown","src_ip_addr":"192.168.149.189","gid":"4d577baa2e000111","process_sha1":"75c5a97f521f760e32a4a9639a653eed862e9c61","process_parent_internal_name":"services.exe","process_parent_path":"C:\\Windows\\System32\\services.exe","process_version":null,"event_date_creation":1667360891707,"mid":"916fb9cf5509058e723735a7414af82d274bcf72c4c839e0644d8e86aa292a1b","process_parent_original_name":"services.exe","process_user":"NT AUTHORITY\\SYSTEM","asset_id":"2742447030210135371","type":"ip_access","uuid":"8A3FAFC5-1D4D-4DD7-850B-BF59C3ACF861","client_id":"9189836-a4e38981588fd663277bc9acecf2d0ba","mac":"00-0C-29-BC-5C-73","src_is_ipv6":"0","asset_oid":"2715651939760080161","dst_host_name":"https","event_type":"IP_Event","process_guid":"86d303c675ce82a4627ae9135f877b1f","dst_ip_addr":"52.168.112.66","process_name":"svchost.exe","process_original_name":"svchost.exe","network_connection_initiated":"0","process_sign":"Microsoft Windows Publisher","dst_is_ipv6":"0","timestamp":1667360896686,"computer_name":"DESKTOP-G1JPE9R","report_ip":"192.168.149.189","group_name":"edr","ip":"10.43.84.110","process_command_line":"C:\\Windows\\System32\\svchost.exe -k utcsvc -p","network_protocol":"tcp","process_parent_sign":"Microsoft Windows Publisher","src_port":49834,"inout":"1","process_internal_name":"svchost.exe","dst_port":"443","process_md5":"9520a99e77d6196d0d09833146424113","process_path":"C:\\Windows\\System32\\svchost.exe","custom_group_paths":null,"process_parent_name":"services.exe","process_parent_command_line":"C:\\Windows\\system32\\services.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "2727394272251774366" |
| group_name | string | 终端分组 | "\u5168\u7f51\u8ba1\ u7b97\u673a" |
| mid | string | 终端唯一标志 | "a7d8e1ab70b563ccbb 19f5165f3e05f9e96cd 2050755bd921331a1c 600ee33a5" |
| mac | string | MAC 地址 | "8C-8C-AA-56-66- 09" |
| computer_name | string | 计算机名称 | "A000629-NC03" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.91.131.38" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627445347381 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "6970251- e2b3a0c398bd9319f0761fc1ed7df898" |
| process_guid | string | 进程GUID | "19df901e0a86e513a042b1a487030517" |
| process_name | string | 进程名称 | "svchost.exe" |
| process_id | string | 进程PID | "1764" |
| process_path | string | 进程路径 | "C:\Windows\System 32\svchost.exe" |
| process_md5 | string | 进程MD5 | "8a0a29438052faed8a 2532da50455756" |
| process_sha1 | string | 进程SHA1 | "a1385ce20ad79f55df 235effd9780c31442aa 234" |
| process_command_line | string | 进程命令行 | "C:\Windows\system32\svchost.exe -kNetworkService -p -sDnscache" |
| process_internal_name | string | 内部名称 | "svchost.exe" |
| process_user | string | 进程用户名称 | "NT AUTHORITY\NETW ORK SERVICE" |
| process_sign | string | 进程签名 | "Microsoft WindowsPublisher" |
| event_date_creation | long | 事件创建时间 | 1627445347259 |
| process_original_name | string | 进程原始文件名 | "svchost.exe" |
| process_parent_original_name | string | 父进程原始文件名 | "services.exe" |
| process_paren | string | 父进程名称 | "services.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\System 32\services.exe" |
| process_parent_command_line | string | 父进程命令行 | "C:\Windows\system32\services.exe" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft WindowsPublisher" |
| process_parent_internal_name | string | 父进程内部名称 | "services.exe" |
| network_protocol | string | 协议 | "udp" |
| inout | string | 出入站 "1"：出站 “0”：入站 | "1" |
| network_connection_initiated | string | 连接发起 "1"：是 “0”：否 | "1" |
| src_is_ipv6 | string | 源是否 IPv6 "0"：否 “1”：是 | "0" |
| src_ip_addr | string | 源 IP | "224.0.0.252" |
| src_host_nam | string | 源HOST | "unknown" |
| src_port | long | 源端口 | 5355 |
| dst_is_ipv6 | string | 目的是否 IPv6 "0"：否 “1”：是 | "0" |
| dst_ip_addr | string | 目的 IP | "192.168.254.141" |
| dst_host_name | string | 目的HOST | "unknown" |
| dst_port | string | 目的端口 | "51738" |
| event_type | string | 操作类型 | "IP_Event" |


#### 4.8.3 DNS 访问（dns_access）

日志格式示例:

```json
{"process_id":"8174","gid":"4d577baa2e000111","process_sha1":"c609a0a7b5950b7b6210176c72fbb58405c4721a","dns_query_results":"192.168.10.130","process_parent_internal_name":"explorer","process_parent_path":"C:\\Windows\\explorer.exe","event_date_creation":1667360912960,"mid":"916fb9cf5509058e723735a7414af82d274bcf72c4c839e0644d8e86aa292a1b","process_parent_original_name":"EXPLORER.EXE","process_user":"NTAUTHORITY\\NETWORKSERVICE","asset_id":"2742447030210135371","type":"dns_access","dns_query_status":0,"uuid":"0f2283b1-565f-4788-b540-e3e2597a5202","client_id":"9189836-a4e38981588fd663277bc9acecf2d0ba","mac":null,"asset_oid":"2715651939760080161","dns_host_name":"file.qaxqa.com","event_type":"DNS_Query","process_guid":"fc5a29b5d423c94cdfacb0f706eecdb7","process_name":"curl.exe","process_original_name":"curl.exe","process_sign":"Microsoft Windows","timestamp":1667360913163,"computer_name":"DESKTOP-G1JPE9R","dns_host_name_md5":"4f9ee2fe4b56059beb75a4d22419dd24","report_ip":null,"group_name":"edr","ip":"10.43.84.110","process_command_line":"curl http://tools.qaxqa.com","process_parent_sign":"Microsoft Windows","process_internal_name":"curl","dns_typed":1,"process_md5":"68ad88cf233ee3e050357df03742600a","process_path":"C:\\Windows\\System32\\curl.exe","custom_group_paths":null,"process_parent_name":"explorer.exe","process_parent_command_line":"C:\\Windows\\explorer.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bbf4f42c6009902" |
| group_name | string | 终端分组 | "afm" |
| mid | string | 终端唯一标志 | "f56abb803263bc57acfcc9a848cd2199d74eae3175e27bb7cdc0637737f87a4a" |
| mac | string | MAC 地址 | "00-50-56-80-CA-40" |
| computer_name | string | 计算机名称 | "DESKTOP- H29B78M" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.0.182" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627449351203 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "8954120- b6ffc5929b73f2e9c2a 5ede96bed0f0f" |
| process_guid | string | 进程GUID | "6b4148efc8828c8748a241d9c627b536" |
| process_name | string | 进程名称 | "WmiPrvSE.exe" |
| process_internal_name | string | 内部名称 | "Wmiprvse.exe" |
| process_original_name | string | 进程原始文件名 | "Wmiprvse.exe" |
| process_parent_name | string | 父进程名称 | "svchost.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\System 32\svchost.exe" |
| process_parent_command_line | string | 父进程命令行 DcomLaunch -p" | "C:\Windows\system32\svchost.exe -k |
| process_parent_sign | string | 父进程文件签名 | "Microsoft WindowsPublisher" |
| process_parent_internal_name | string | 父进程内部名称 | "svchost.exe" |
| process_parent_original_name | string | 父进程原始文件名 | "svchost.exe" |
| process_id | string | 进程PID | "4016" |
| process_path | string | 进程路径 | "C:\Windows\System 32\wbem\WmiPrvSE. exe" |
| process_md5 | string | 进程MD5 | "64aca4f48771a5ba50cd50f2410632ad" |
| process_sha1 | string | 进程SHA1 | "f43bb99194f75a0fc535700d688e45750c4ff 14d" |
| process__command_line | string | 进程命令行 | "C:\\Windows\\system 32\\wbem\\wmiprvse. exe" |
| event_date_creation | long | 事件创建时间 | 1627449341523 |
| process_user | string | 进程用户名称 | "NT AUTHORITY\NETW ORK SERVICE" |
| process_sign | string | 进程签名 | "Microsoft Windows" |
| dns_host_name | string | 域名 H29B78M" | "DESKTOP- |
| dns_host_name_md5 | string | 域名MD5 | "53f6be07758ba58e79c0dd2ea2e979b1" |
| dns_query_status | long | DNS 查询状态 | 87 |
| dns_query_results | string | DNS 查询结果 | null, |
| dns_typed | long | DNS 类型 1 ：ipv428：ipv6 | 1 |
| event_type | string | 操作类型 | "DNS_Query" |


#### 4.8.4 注册表变更（registry_changes）

日志格式示例：

```json
{"process_id":"712","gid":"4bc3bcc006008d8d","process_sha1":"28f7fb54c7bcd9d6e71669ea5bddf72ea65311ce","process_parent_internal_name":"WinInit","process_parent_path":"C:\\Windows\\System32\\wininit.exe","event_date_creation":1627449709640,"mid":"b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1","process_parent_original_name":"WinInit.exe","process_user":"NT AUTHORITY\\SYSTEM","asset_id":"100103","type":"registry_changes","uuid":"40047D94-FB6C-4F47-952F-57E2F7AA50FB","client_id":"6323506-5135d4dc97d46f450fe21e09427bf918","mac":"00-50-56-80-49-81","asset_oid":"2643739354052240311","event_type":"registry_add_value","process_guid":"ffc6f9e8c8bb37130826384c9c6d9257","process_name":"lsass.exe","process_original_name":"lsass.exe","registry_key_path":"\\REGISTRY\\MACHINE\\SYSTEM\\ControlSet001\\Services\\W32Time\\SecureTimeLimits","registry_key_path_renamed":null,"process_sign":null,"timestamp":1627449711214,"computer_name":"DESKTOP-AACOVHR","report_ip":"10.41.1.142","group_name":"haoshuqing","ip":"192.168.129.0","registry_value_type":"11","process_command_line":"C:\\Windows\\system32\\lsass.exe","process_parent_sign":"Microsoft Windows Publisher","process_internal_name":"lsass.exe","registry_value_details":"132719233109094736","process_md5":"15a556def233f112d127025ab51ac2d3","process_path":"C:\\Windows\\System32\\lsass.exe","registry_value_details_new":null,"registry_value_name":"SecureTimeEstimated","custom_group_paths":null,"process_parent_name":"wininit.exe","process_parent_command_line":"wininit.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc3bcc006008d8d" |
| group_name | string | 终端分组 | "haoshuqing" |
| mid | string | 终端唯一标志 | "b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1" |
| mac | string | MAC 地址 | "00-50-56-80-49-81" |
| computer_name | string | 计算机名称 | "DESKTOP- AACOVHR" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.1.142" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627449711214 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "6323506- 5135d4dc97d46f450fe 21e09427bf918" |
| process_guid | string | 进程GUID | "ffc6f9e8c8bb37130826384c9c6d9257" |
| process_name | string | 进程名称 | "lsass.exe" |
| process_id | string | 进程PID | "712" |
| process_path | string | 进程路径 | "C:\Windows\System 32\lsass.exe" |
| process_internal_name | string | 内部名称 | "lsass.exe" |
| process_sign | string | 进程签名 | null |
| process_md5 | string | 进程MD5 | "15a556def233f112d127025ab51ac2d3" |
| process_sha1 | string | 进程SHA1 | "28f7fb54c7bcd9d6e71669ea5bddf72ea65311ce" |
| process_command_line | string | 进程命令行 | "C:\Windows\system32\lsass.exe" |
| process_user | string | 进程用户名称 | "NT AUTHORITY\SYST EM" |
| event_date_creation | long | 事件创建时间 | 1627449709640 |
| process_original_name | string | 进程原始文件名 | "lsass.exe" |
| process_parent_name | string | 父进程名称 | "wininit.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\System 32\wininit.exe" |
| process_parent_command_line | string | 父进程命令行 | "wininit.exe" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft WindowsPublisher" |
| process_parent_internal_name | string | 父进程内部名称 | "WinInit" |
| process_parent_original_name | string | 父进程原始文件名 | "WinInit.exe" |
| registry_key_path | string | 注册表_项路径 | "\REGISTRY\MACHI NE\SYSTEM\ControlSet001\Services\W32Time\SecureTimeLimits" |
| registry_key_path_renamed | string | 注册表_新项路径 | null |
| registry_value_name | string | 注册表_值名称 | "SecureTimeEstimated" |
| registry_value_type | string | 注册表_数据类型 REG_NONE 0REG_SZ 1REG_EXPAND_SZ 2REG_BINARY 3REG_DWORD 4REG_DWORD_BIG_ENDIAN 5REG_LINK 6REG_MULTI_SZ 7 | "11" |
| registry_value_details | string | 注册表_数据 | "132719233109094736" |
| registry_value_details_new | string | 注册表_新数据 | null |
| event_type | string | 操作类型 registry_add_key（添加 key） registry_rename_key（修改 key 名称） registry_delete_key（删除 key） registry_add_value（添加 value 值） registry_set_value（修改 value 值） registry_delete_value（删除 value值） | "registry_add_value" |



#### 4.8.5 文件操作（file_operations）

日志格式示例：

```json
{"file_path":"C:\\Windows\\Temp\\SDIAG_84cccdb8-a434-424c-af96-8921a6d2ee6c\\RS_RemoveShortcuts.ps1","process_id":"1060","gid":"2727394272251774366","process_sha1":"61478d71931fb3e304bc341236ab0db1d6c26e09","process_parent_internal_name":"services.exe","removable_device":"0","process_parent_path":"C:\\Windows\\System32\\services.exe","event_date_creation":1627449831229,"mid":"b6d4ca293c6e931c31b3cc909d8c7332d190c8c17130e141859129a6ce674ea2","process_parent_original_name":"services.exe","process_user":"Test-PC\\Administrator","asset_id":"100103","type":"file_operations","uuid":"E8B258D8-3F12-40D6-B448-1042A0EFC6F3","client_id":"9471996-b8aa890f68f521db5e5c5d5e1780f4d4","mac":"00-50-56-80-5A-A1","asset_oid":"2643739354052240311","event_type":"file_delete","process_guid":"7b34d5358b5cd1f14b18cb6a0eb29551","file_md5":"8be490431e6ac9b3859f1bc544caf3a7","process_name":"taskhost.exe","process_original_name":"taskhost.exe","process_sign":"Microsoft Windows","timestamp":1627449830542,"computer_name":"Test-PC","report_ip":"10.41.0.215","group_name":"全网计算机","file_name":"RS_RemoveShortcuts.ps1","ip":"192.168.129.0","process_command_line":"\"taskhost.exe\"","process_parent_sign":"Microsoft Windows","target_device":null,"process_internal_name":"taskhost.exe","file_name_renamed":null,"file_previous_date_creation":0,"process_md5":"517110bd83835338c037269e603db55d","process_path":"C:\\Windows\\System32\\taskhost.exe","custom_group_paths":null,"file_path_renamed":null,"process_parent_name":"services.exe","file_date_creation":0,"process_parent_command_line":"C:\\Windows\\system32\\services.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "2727394272251774366" |
| group_name | string | 终端分组 | "\u5168\u7f51\u8ba1\ u7b97\u673a" |
| mid | string | 终端唯一标志 | "b6d4ca293c6e931c31b3cc909d8c7332d190c8c17130e141859129 |
| mac | string | MAC 地址 | "00-50-56-80-5A-A1" |
| computer_name | string | 计算机名称 | "Test-PC" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.0.215" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627449830542 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "9471996- b8aa890f68f521db5e5c5d5e1780f4d4" |
| process_guid | string | 进程GUID | "7b34d5358b5cd1f14b18cb6a0eb29551" |
| process_name | string | 进程名称 | "taskhost.exe" |
| process_id | string | 进程PID | "1060" |
| process_path | string | 进程路径 | "C:\Windows\System 32\taskhost.exe" |
| process_md5 | string | 进程MD5 | "517110bd83835338c 037269e603db55d" |
| process_sha1 | string | 进程SHA1 | "61478d71931fb3e304bc341236ab0db1d6c 26e09" |
| process_user | string | 进程用户名称 | "Test- |
| process_original_name | string | 进程原始文件名 | "taskhost.exe" |
| removable_device | string | 移动设备 | "0" |
| target_device | string | 目标设备 | null |
| file_previous_date_creation | long | 文件上次创建时间 | 0 |
| process_parent_name | string | 父进程名称 | "services.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\System 32\services.exe" |
| process_parent_command_line | string | 父进程命令行 | "C:\Windows\system32\services.exe" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft Windows" |
| process_parent_internal_name | string | 父进程内部名称 | "services.exe" |
| process_parent_original_name | string | 父进程原始文件名 | "services.exe" |
| process_sign | string | 进程签名 | "Microsoft Windows" |
| process_internal_name | string | 内部名称 | "taskhost.exe" |
| process_command_line | string | 进程命令行 | "\"taskhost.exe\"" |
| event_date_creation | long | 事件创建时间 | 1627449831229 |
| file_name | string | 文件名称 | "RS_RemoveShortcuts.ps1" |
| file_path | string | 文件路径 | "C:\Windows\Temp\S DIAG_84cccdb8- a434-424c-af96- 8921a6d2ee6c\RS_RemoveShortcuts.ps1" |
| file_date_creation | long | 文件创建时间 | 0 |
| file_md5 | string | 文件md5 | "8be490431e6ac9b3859f1bc544caf3a7" |
| file_name_renamed | string | 修改后文件名 | null |
| file_path_renamed | string | 修改后文件全路径 | null |
| event_type | string | 操作类型 file_create（创建文件） file_write（写文件） file_delete（删除文件） file_rename（重命名文件） file_created_stream(文件流创建) file_creation_time(修改文件创 建时间) file_creation_time(修改文件创 建时间) | "file_delete" |


file_creation_time(修改文件创
建时间)

#### 4.8.6 账户变更（account_changes）

日志格式示例：

```json
{"process_id":"6622","gid":"2727394272251774366","process_sha1":"86b4bc9e76114107ae46f08c432bf87d95a16bce","process_parent_internal_name":"QAX","process_parent_path":"d://soft//lanxin","event_date_creation":1627367067137650300,"mid":"3cbb20372851ecd40886792f1ae25de8f660f2eb861317da3996634f602f5dfc","process_parent_original_name":"QAX","process_user":"OhSeHun","asset_id":"100103","type":"account_changes","uuid":"79437c73-59eb-1b9f-3888-6a7f8caece12","client_id":"4619170-2c801b024ef0cdf4c1a1930d5bdc4b7f","mac":"00-0C-29-36-8A-0B","asset_oid":"2643739354052240311","account_user":"SeHun","event_type":"user_added","process_guid":"90e987c9-574a-f0a2-b77e-2c7b179aa019","process_name":"lanxin.exe","process_original_name":"SeHun","account_name":"SeHun","process_sign":"QiAnXin","timestamp":1627367067142,"computer_name":"DESKTOP-AC7ORSB","report_ip":"192.168.65.191","group_name":"全网计算机","ip":"10.91.130.43","process_command_line":"kill lanxin.exe","process_parent_sign":"QiAnXin","process_internal_name":"SeHun","process_md5":"4c1c375c5e60468d95a101a6da8d825f","process_path":"d://soft//lanxin","custom_group_paths":null,"process_parent_name":"QAX","process_parent_command_line":"kill lanxin.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "2727394272251774366" |
| group_name | string | 终端分组 | "\u5168\u7f51\u8ba1\ u7b97\u673a" |
| mid | string | 终端唯一标志 | "3cbb20372851ecd40886792f1ae25de8f660f2eb861317da3996634f602f5dfc" |
| mac | string | MAC 地址 | "00-0C-29-36-8A-0B" |
| computer_name | string | 计算机名称 | "DESKTOP- AC7ORSB" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "192.168.65.191" |
| ip | string | 终端通信 IPV4地址 | "10.91.130.43" |
| timestamp | long | 日志上报时间 | 1627367067142 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "4619170- 2c801b024ef0cdf4c1a 1930d5bdc4b7f" |
| process_guid | string | 进程GUID | "90e987c9-574a-f0a2- b77e-2c7b179aa019" |
| process_name | string | 进程名称 | "lanxin.exe" |
| process_id | string | 进程PID | "6622" |
| process_internal_name | string | 内部名称 | "SeHun" |
| process_original_name | string | 进程原始文件名 | "SeHun" |
| process_parent_name | string | 父进程名称 | "QAX" |
| process_parent_path | string | 父进程全路径 | "d://soft//lanxin" |
| process_parent_command_line | string | 父进程命令行 | "kill lanxin.exe" |
| process_parent_sign | string | 父进程文件签名 | "QiAnXin" |
| process_paren | string | 父进程内部名称 | "QAX" |
| process_parent_original_name | string | 父进程原始文件名 | "QAX" |
| process_path | string | 进程路径 | "d://soft//lanxin" |
| process_md5 | string | 进程MD5 | "4c1c375c5e60468d95a101a6da8d825f" |
| process_sha1 | string | 进程SHA1 | "86b4bc9e76114107ae46f08c432bf87d95a16bce" |
| process__command_line | string | 进程命令行 | "kill lanxin.exe" |
| process_sign | string | 进程签名 | "QiAnXin" |
| event_date_creation | long | 事件创建时间 | 1627367067137650300 |
| account_user | string | 账户用户名称 | "SeHun" |
| process_user | string | 进程用户名称 | "OhSeHun" |
| account_name | string | 账户名称 | "SeHun" |
| event_type | string | 操作类型 user_added（增加用户） usergroup_changed（修改分组） userpwd_changed（修改密码） userinfo_changed（修改用户信 息） user_deleted（删除用户） 息） user_deleted（删除用户） | "user_added" |


息）
user_deleted（删除用户）

#### 4.8.7 邮件附件传输（mail_files）

日志格式示例:

```json
{"process_id":"8752","gid":null,"process_sha1":"5957a8f573cd4e788a7d3d25e50a4a1e7079736a","subject":"OhSeHun","event_date_creation":1627357710139491000,"mid":"90ba61f4e3871b82d2e1d1e9fb0633b71d7a46d2fcf707a341575c193ca4a146","process_user":"OhSeHun","asset_id":"100103","type":"mail_files","uuid":"5220768a-76d1-a1e9-3c69-fe5b14f35358","client_id":"3723289-b8016bd6e304609b8ac3b7738b22ff68","mac":"00-0C-29-BF-1A-72","asset_oid":"2643739354052240311","event_type":"email_sent","process_guid":"cd7c18d5-7ba6-7a83-2ba4-b510fbc82e72","attachment":"SeHun","process_name":"lanxin.exe","from":"SeHun","process_sign":"QiAnXin","timestamp":1627357710221,"computer_name":"WIN-GEI","report_ip":"192.168.42.137","group_name":null,"ip":"10.91.235.7","process_command_line":"kill lanxin.exe","process_internal_name":"SeHun","process_md5":"b97e3e7a9e64493894bd3a71a4fd0482","process_path":"d://soft//lanxin","to":"SeHun","custom_group_paths":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | null |
| group_name | string | 终端分组 | null |
| mid | string | 终端唯一标志 | "90ba61f4e3871b82d2e1d1e9fb0633b71d7a 46d2fcf707a341575c193ca4a146" |
| mac | string | MAC 地址 | "00-0C-29-BF-1A-72" |
| computer_name | string | 计算机名称 | "WIN-GEI" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "192.168.42.137" |
| ip | string | 终端通信 IPV4地址 | "10.91.235.7" |
| timestamp | long | 日志上报时间 | 1627357710221 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "3723289- b8016bd6e304609b8ac3b7738b22ff68" |
| process_guid | string | 进程GUID | "cd7c18d5-7ba6- 7a83-2ba4- b510fbc82e72" |
| process_name | string | 进程名称 | "lanxin.exe" |
| process_id | string | 进程PID | "8752" |
| process_internal_name | string | 内部名称 | "SeHun" |
| process_path | string | 进程路径 | "d://soft//lanxin" |
| process_md5 | string | 进程MD5 | "b97e3e7a9e64493894bd3a71a4fd0482" |
| process_sha1 | string | 进程SHA1 | "5957a8f573cd4e788a 7d3d25e50a4a1e7079736a" |
| process_sign | string | 进程签名 | "QiAnXin" |
| process__command_line | string | 进程命令行 | "kill lanxin.exe" |
| event_date_creation | long | 事件创建时间 | 1627357710139491000 |
| process_user | string | 进程用户名称 | "OhSeHun" |
| from | string | 发件人 | "SeHun" |
| to | string | 收件人 | "SeHun" |
| subject | string | 邮件主题 | "OhSeHun" |
| attachment | string | 附件 | "SeHun" |
| event_type | string | 操作类型 email_sent（发送邮件） email_received（接收邮件） email_sent（发送邮件） email_received（接收邮件） | "email_sent" |


email_sent（发送邮件）
email_received（接收邮件）

#### 4.8.8 U 盘文件传输（udisk_files）

日志格式示例:

```json
{"file_path":"d://soft","process_id":"1426","gid":"4bba25474a009da1","process_sha1":"49a4b0e9c2ba4cd2854f47f42e8f94392a5ef006","process_parent_internal_name":"QAX","process_parent_path":"d://soft//lanxin","event_date_creation":1627357486968470000,"mid":"801b15f390dee022bcafb614702c4bc65b7e2553dc0a54b30d0fc583b8f89ad0","process_parent_original_name":"QAX","process_user":"OhSeHun","asset_id":"100103","type":"udisk_files","uuid":"45549e04-74fa-3ef4-ebb7-82980084fae1","client_id":"6323803-c090773040819dc3e02e8f7564acd739","mac":"00-50-56-8E-1E-5A","asset_oid":"2643739354052240311","event_type":"ufile_copied","process_guid":"3bf74116-6d63-b8b4-a0fe-2934451a7cfb","file_md5":"eba81b225ab44df1b8cfdfa14c313170","process_name":"lanxin.exe","process_original_name":"SeHun","process_sign":"QiAnXin","timestamp":1627357487385,"usb_sn":"1234-5678-9010","computer_name":"Test-PC","report_ip":"10.41.4.21","group_name":"zss","ip":"192.168.129.0","process_command_line":"kill lanxin.exe","process_parent_sign":"QiAnXin","file_path_new":"d://soft","process_internal_name":"SeHun","process_md5":"74a5fb6ffdf845b39bc0ea3481e77573","process_path":"d://soft//lanxin","custom_group_paths":null,"process_parent_name":"QAX","usb_sn_new":"0109-8765-4321","process_parent_command_line":"kill lanxin.exe"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bba25474a009da1" |
| group_name | string | 终端分组 | "zss" |
| mid | string | 终端唯一标志 | "801b15f390dee022bcafb614702c4bc65b7e2553dc0a54b30d0fc583b8f89ad0" |
| mac | string | MAC 地址 | "00-50-56-8E-1E-5A" |
| computer_name | string | 计算机名称 | "Test-PC" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.4.21" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627357487385 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "6323803- c090773040819dc3e02e8f7564acd739" |
| process_guid | string | 进程GUID | "3bf74116-6d63- b8b4-a0fe- 2934451a7cfb" |
| process_name | string | 进程名称 | "lanxin.exe" |
| process_id | string | 进程PID | "1426" |
| process_path | string | 进程路径 | "d://soft//lanxin" |
| process_sign | string | 进程签名 | "QiAnXin" |
| process_internal_name | string | 内部名称 | "SeHun" |
| process_md5 | string | 进程MD5 | "74a5fb6ffdf845b39bc 0ea3481e77573" |
| process_sha1 | string | 进程SHA1 | "49a4b0e9c2ba4cd2854f47f42e8f94392a5ef 006" |
| process_command_line | string | 进程命令行 | "kill lanxin.exe" |
| event_date_creation | long | 事件创建时间 | 1627357486968470000 |
| process_user | string | 进程用户名称 | "OhSeHun" |
| process_original_name | string | 进程原始文件名 | "SeHun" |
| process_parent_name | string | 父进程名称 | "QAX" |
| process_parent_path | string | 父进程全路径 | "d://soft//lanxin" |
| process_parent_command_line | string | 父进程命令行 | "kill lanxin.exe" |
| process_parent_sign | string | 父进程文件签名 | "QiAnXin" |
| process_parent_internal_name | string | 父进程内部名称 | "QAX" |
| process_parent_original_name | string | 父进程原始文件名 | "QAX" |
| file_path | string | 文件路径 | "d://soft" |
| usb_sn | string | U盘序列号 | "1234-5678-9010" |
| usb_sn_new | string | 新U盘序列号 | "0109-8765-4321" |
| file_md5 | string | 文件MD5 | "eba81b225ab44df1b8cfdfa14c313170" |
| file_path_new | string | 目标文件路径 | "d://soft" |
| event_type | string | 操作类型 ufile_copied（U盘文件拷贝） ufile_moved（U盘文件剪切） ufile_delete（U盘文件删除） ufile_write（U盘文件写关闭） ufile_copied（U盘文件拷贝） ufile_moved（U盘文件剪切） ufile_delete（U盘文件删除） ufile_write（U盘文件写关闭） | "ufile_copied" |


ufile_copied（U盘文件拷贝）
ufile_moved（U盘文件剪切）
ufile_delete（U盘文件删除）
ufile_write（U盘文件写关闭）

#### 4.8.9 IM/浏览器/下载工具文件传输（file_download）

日志格式示例:

```json
{"file_path":"C:\\Users\\Administrator\\Downloads\\外設管理報表_2021-07-28_14-45-50.zip","process_id":"11448","gid":"4bc8aa1eea00935b","process_sha1":"957004abeef46ef5b5365f668f26868434e4d040","event_date_creation":1627454812883,"mid":"420fe5f97a7783694b9d2786a53814e25d0faf92ac901293a1fa6078cb8714d1","process_user":"A022139-NC\\Administrator","asset_id":"100103","type":"file_download","uuid":"AA5E2D6A-7835-4A91-8C8A-48299F00B93D","client_id":"3951639-29fae4e110de643c7da7ee98f1eb4e4f","mac":"98-FA-9B-52-0F-42","asset_oid":"2643739354052240311","event_type":"browser_files","process_guid":"3d993feb6ecc03a5f68f17a96dd14810","file_md5":"55f625bb7708f8d8b13985aa6f5b64b5","process_name":"chrome.exe","process_sign":"Google LLC","timestamp":1627454812200,"computer_name":"A022139-NC","file_sha1":"7b41f36acfba2887804464e2859ee40108dc0d15","report_ip":"10.91.130.43","group_name":"自由mlj","file_name":"外設管理報表_2021-07-28_14-45-50.zip","ip":"192.168.129.0","process_command_line":"\"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe\" ","file_size":78598,"process_internal_name":"chrome_exe","process_md5":"74859601fb4beea84b40d874ccb56cab","process_path":"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe","custom_group_paths":null,"file_date_creation":1627454805058}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc8aa1eea00935b" |
| group_name | string | 终端分组 | "\u81ea\u7531mlj" |
| mid | string | 终端唯一标志 | "420fe5f97a7783694b 9d2786a53814e25d0faf92ac901293a1fa6078cb8714d1" |
| mac | string | MAC 地址 | "98-FA-9B-52-0F-42" |
| computer_na | string | 计算机名称 | "A022139-NC" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.91.130.43" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627454812200 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "3951639- 29fae4e110de643c7da 7ee98f1eb4e4f" |
| process_guid | string | 进程GUID | "3d993feb6ecc03a5f68f17a96dd14810" |
| process_name | string | 进程名称 | "chrome.exe" |
| process_id | string | 进程PID | "11448" |
| process_internal_name | string | 内部名称 | "chrome_exe" |
| process_path | string | 进程路径 | "C:\Program Files (x86)\Google\Chrome \Application\chrome.exe" |
| process_md5 | string | 进程MD5 | "74859601fb4beea84b 40d874ccb56cab" |
| process_sign | string | 进程签名 | "Google LLC" |
| process_sha1 | string | 进程SHA1 | "957004abeef46ef5b5365f668f26868434e4d |
| process_command_line | string | 进程命令行 | "\"C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe\" " |
| event_date_creation | long | 事件创建时间 | 1627454812883 |
| process_user | string | 进程用户名称 | "A022139- NC\Administrator" |
| file_md5 | string | 文件md5 | "55f625bb7708f8d8b13985aa6f5b64b5" |
| file_name | string | 文件名称 | "\u5916\u8a2d\u7ba1\ u7406\u5831\u8868_2021-07-28_14-45- 50.zip" |
| file_path | string | 文件路径 | "C:\\Users\\Administrator\\Downloads\\\u5916\u8a2d\u7ba1\u7406\u5831\u8868_2021- 07-28_14-45-50.zip" |
| file_date_creation | long | 文件创建时间 | 1627454805058 |
| file_size | long | 文件大小 | 78598 |
| file_sha1 | string | 文件hash | "7b41f36acfba2887804464e2859ee40108dc 0d15" |
| event_type | string | 操作类型 im_files（IM 文件传输） download_tool_files(下载工具 文件传输) browser_files(浏览器文件传输) im_files（IM 文件传输） download_tool_files(下载工具 文件传输) browser_files(浏览器文件传输) | "browser_files" |


im_files（IM 文件传输）
download_tool_files(下载工具
文件传输)
browser_files(浏览器文件传输)

#### 4.8.10 Powershell 命令执行（powershell_execute）

日志格式示例:

```json
{"process_id":"4772","gid":"4bc2bf101c009de6","keywords":"0x0","powershell_create_time":1627043524000,"event_date_creation":1627043525573,"mid":"435b3d449542b76b80b759126277a723539449f845863a7b53fb8271679c7235","process_user":"DESKTOP-B82QDP7\\test","asset_id":"100103","type":"powershell_execute","uuid":"0384A8A1-2338-454B-97A2-A9219897581F","client_id":"1715985-50bf1fd105d1dbca9fd757afd8dc41ff","mac":"00-0C-29-C0-99-5D","asset_oid":"2643739354052240311","thread_id":"8468","event_type":"powershell_execute","process_guid":"3e6be310dd2c293f17a57847df4f4446","script_command":null,"process_sign":"Microsoft Windows","security_id":"S-1-5-21-4198477856-4215284876-473421669-1001","timestamp":1627043525980,"computer_name":"DESKTOP-B82QDP7","report_ip":"192.168.202.139","group_name":"liujp","ip":"192.168.129.0","script_id":null,"user_data":null,"context_info":" 严重性 = Informational\r\n 主机名= ConsoleHost\r\n 主机版本 = 5.1.18362.1593\r\n 主机 ID = 7b6ebf17-4214-48e9-bb6e-9db4f449c38b\r\n 主机应用程序 =C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe\r\n 引擎版本 = 5.1.18362.1593\r\n 运行空间ID = 3ed243fb-e5ae-4421-bc3a-ebfc882fb79d\r\n 管道 ID = 8\r\n 命令名称 = Set-StrictMode\r\n 命令类型 = Cmdlet\r\n 脚本名称 = C:\\Program Files\\WindowsPowerShell\\Modules\\PSReadline\\2.0.0\\PSReadLine.psm1\r\n 命令路径 = \r\n 序列号 = 34\r\n 用户 = DESKTOP-B82QDP7\\test\r\n 已连接用户 =\r\n Shell ID = Microsoft.PowerShell\r\n","process_internal_name":"POWERSHELL","event_id":"4103","custom_group_paths":null,"powershell_payload":"CommandInvocation(Set-StrictMode):“Set-StrictMode”\r\nParameterBinding(Set-StrictMode): 名称 =“Off”；值 =“True”\r\n"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc2bf101c009de6" |
| group_name | string | 终端分组 | "liujp" |
| mid | string | 终端唯一标志 | "435b3d449542b76b80b759126277a723539449f845863a7b53fb8271679c7235" |
| mac | string | MAC 地址 | "00-0C-29-C0-99-5D" |
| computer_name | string | 计算机名称 | "DESKTOP- B82QDP7" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "192.168.202.139" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627043525980 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "1715985- 50bf1fd105d1dbca9fd 757afd8dc41ff" |
| event_id | string | 事件 ID | "4103" |
| event_date_creation | long | 事件创建时间 | 1627043525573 |
| process_user | string | 进程用户名称 | "DESKTOP- B82QDP7\test" |
| keywords | string | 关键字 | "0x0" |
| powershell_create_time | long | 创建时间 | 1627043524000 |
| process_id | string | 进程 ID | "4772" |
| process_internal_name | string | 内部名称 | "POWERSHELL" |
| process_sign | string | 进程签名 | "Microsoft Windows" |
| process_guid | string | 进程GUID | "3e6be310dd2c293f17a57847df4f4446" |
| thread_id | string | 线程 ID | "8468" |
| security_id | string | 用户安全 ID | "S-1-5-21- 4198477856- 4215284876- 473421669-1001" |
| script_command | string | 脚本命令 | null |
| script_id | string | 脚本 ID | null |
| context_info | string | 环境信息 | " \u4e25\u91cd\u6027 = Informational\r\n \u4e3b\u673a\u540d = ConsoleHost\r\n \u4e3b\u673a\u7248\u 672c = 5.1.18362.1593\r\n \u4e3b\u673a ID = 7b6ebf17-4214-48e9- bb6e- 9db4f449c38b\r\n \u4e3b\u673a\u5e94\u 7528\u7a0b\u5e8f =C:\\Windows\\System32\\WindowsPower |


Shell\\v1.0\\powershel
l.exe\r\n
\u5f15\u64ce\u7248\u
672c =
5.1.18362.1593\r\n
\u8fd0\u884c\u7a7a\u
95f4 ID = 3ed243fb-
e5ae-4421-bc3a-
ebfc882fb79d\r\n
\u7ba1\u9053 ID =
8\r\n
\u547d\u4ee4\u540d\u
79f0 = Set-
StrictMode\r\n
\u547d\u4ee4\u7c7b\u
578b = Cmdlet\r\n
\u811a\u672c\u540d\u
79f0 = C:\\Program
Files\\WindowsPower
Shell\\Modules\\PSRe
adline\\2.0.0\\PSRead
Line.psm1\r\n
\u547d\u4ee4\u8def\u
5f84 = \r\n
\u5e8f\u5217\u53f7 =
34\r\n \u7528\u6237 =
DESKTOP-
B82QDP7\\test\r\n


| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| user_data | string | 用户信息 | null |
| powershell_payload | string | 负载信息 | "CommandInvocation (Set-StrictMode):“Set- StrictMode”\r\nParameterBinding(Set- StrictMode): \u540d\u79f0 =“Off”；\u503c =“True”\r\n" |
| event_type | string | 操作类型 | "powershell_execute" |


#### 4.8.11 命名管道事件（pipe_event）

日志格式示例:

```json
{"process_id":"12900","gid":"4bc8aa1eea00935b","process_sha1":"8288cdc1f6ab89a159e5a1a17a22f4aeb7838a61","event_date_creation":1627455479370,"mid":"420fe5f97a7783694b9d2786a53814e25d0faf92ac901293a1fa6078cb8714d1","process_user":"A022139-NC\\Administrator","asset_id":"100103","type":"pipe_event","uuid":"755BE8CB-7288-4439-AF44-959EDD216DD6","client_id":"3951639-29fae4e110de643c7da7ee98f1eb4e4f","mac":"98-FA-9B-52-0F-42","asset_oid":"2643739354052240311","event_type":"pipe_connect","process_guid":"877cefb19e05cdef8538bf65bbd160fb","process_name":"firefox.exe","process_sign":"Mozilla Corporation","timestamp":1627455479377,"computer_name":"A022139-NC","report_ip":"10.91.130.43","group_name":"自由mlj","ip":"192.168.129.0","process_command_line":"\"C:\\Program Files\\Mozilla Firefox\\firefox.exe\" ","pipe_name":"\\\\.\\pipe\\chrome.12900.12.57862652","process_internal_name":"Firefox","process_md5":"114f747105eb237bff0802b68d07714d","process_path":"C:\\Program Files\\Mozilla Firefox\\firefox.exe","custom_group_paths":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc8aa1eea00935b" |
| group_name | string | 终端分组 | "\u81ea\u7531mlj" |
| mid | string | 终端唯一标志 | "420fe5f97a7783694b 9d2786a53814e25d0faf92ac901293a1fa6078cb8714d1" |
| mac | string | MAC 地址 | "98-FA-9B-52-0F-42" |
| computer_name | string | 计算机名称 | "A022139-NC" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.91.130.43" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627455479377 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "3951639- 29fae4e110de643c7da 7ee98f1eb4e4f" |
| process_guid | string | 进程GUID | "877cefb19e05cdef8538bf65bbd160fb" |
| process_name | string | 进程名称 | "firefox.exe" |
| process_id | string | 进程PID | "12900" |
| process_internal_name | string | 内部名称 | "Firefox" |
| process_path | string | 进程路径 | "C:\ProgramFiles\MozillaFirefox\firefox.exe" |
| process_md5 | string | 进程MD5 | "114f747105eb237bff 0802b68d07714d" |
| process_sign | string | 进程签名 | "Mozilla Corporation" |
| process_sha1 | string | 进程SHA1 | "8288cdc1f6ab89a159e5a1a17a22f4aeb7838 |
| process_command_line | string | 进程命令行 | "\"C:\\ProgramFiles\\MozillaFirefox\\firefox.exe\" " |
| event_date_creation | long | 事件创建时间 | 1627455479370 |
| process_user | string | 进程用户名称 | "A022139- NC\Administrator" |
| pipe_name | string | 管道名称 | "\\\\.\\pipe\\chrome.12900.12.57862652" |
| event_type | string | 操作类型 pipe_create 管道创建 pipe_connect 管道连接 | "pipe_connect" |


#### 4.8.12 进程权限信息（process_access）

日志格式示例:

```json
{"process_id":"9972","gid":"4bc3bcc006008d8d","process_granted_access":"2097151","process_sha1":"7b00899299bb7e868597d81a4529d1f60be0937a","event_date_creation":1627042984833,"mid":"b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1","process_user":"DESKTOP-AACOVHR\\test","asset_id":"100103","type":"process_access","target_process_guid":"30405e49a15ca5dc77e402da8f2c1e82","uuid":"78BE66A5-E762-4B23-9FED-D20E6CED8B98","client_id":"6323506-5135d4dc97d46f450fe21e09427bf918","mac":"00-50-56-80-49-81","asset_oid":"2643739354052240311","thread_id":"9308","event_type":"process_access","process_guid":"cf2061891f9eff68e437a19586822333","process_name":"procexp64.exe","process_sign":"Sysinternals","timestamp":1627042985518,"computer_name":"DESKTOP-AACOVHR","report_ip":"10.41.1.142","group_name":"haoshuqing","ip":"192.168.129.0","process_command_line":"\"C:\\Users\\test\\Desktop\\procexp.exe\" ","target_process_path":"C:\\Windows\\System32\\winlogon.exe","process_internal_name":"Process Explorer","process_call_trace":null,"process_md5":"8fc4ceb909fad90e8171696968caa08a","process_path":"C:\\Users\\test\\Desktop\\procexp64.exe","custom_group_paths":null,"target_process_id":"560"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc3bcc006008d8d" |
| group_name | string | 终端分组 | "haoshuqing" |
| mid | string | 终端唯一标志 | "b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1" |
| mac | string | MAC 地址 | "00-50-56-80-49-81" |
| computer_name | string | 计算机名称 | "DESKTOP- AACOVHR" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.1.142" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627042985518 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "6323506- 5135d4dc97d46f450fe 21e09427bf918" |
| process_guid | string | 进程GUID | "cf2061891f9eff68e437a19586822333" |
| process_name | string | 进程名称 | "procexp64.exe" |
| process_id | string | 进程PID | "9972" |
| process_internal_name | string | 内部名称 | "Process Explorer" |
| event_date_creation | long | 事件创建时间 | 1627042984833 |
| process_path | string | 进程路径 | "C:\Users\test\Deskto |
| process_md5 | string | 进程MD5 | "8fc4ceb909fad90e8171696968caa08a" |
| process_sign | string | 进程签名 | "Sysinternals" |
| process_sha1 | string | 进程SHA1 | "7b00899299bb7e868597d81a4529d1f60be 0937a" |
| process_user | string | 进程用户名称 | "DESKTOP- AACOVHR\test" |
| process__command_line | string | 进程命令行 | "\"C:\\Users\\test\\Desktop\\procexp.exe\" " |
| thread_id | string | 线程id | "9308" |
| target_process_guid | string | 被访问进程GUID | "30405e49a15ca5dc77e402da8f2c1e82" |
| target_process_id | string | 被访问进程PID | "560" |
| target_process_path | string | 被访问进程路径 | "C:\Windows\System 32\winlogon.exe" |
| process_granted_access | string | 访问权限 | "2097151" |
| process_call_trace | string | 栈回溯 | null |
| event_type | string | 操作类型 | "process_access" |


#### 4.8.13 WMI 事件（wmi_event）

日志格式示例:

```json
{"source_process_md5":"e2de6500de1148c7f6027ad50ac8b891","process_sha1":"1f912d4bec338ef10b7c9f19976286f8acc4eb97","process_parent_internal_name":"services.exe","event_date_creation":1657183969060,"asset_id":"2764919164756821150","type":"wmi_event","uuid":"D762B2F8-2027-4801-96A3-4D9D71C0E2B3","wmi_consumer_name":null,"client_id":"1505247-5135d4dc97d46f450fe21e09427bf918","wmi_filter_name":null,"asset_oid":"2715651939760080161","event_type":"wmi_execute","process_guid":"e859c18a162703ac8e4e12731bd94db3","process_name":"svchost.exe","wmi_wql_extend":null,"execute_method_type":"WmiExec","group_name":"全网计算机","ip":"10.41.1.142","process_command_line":"C:\\Windows\\system32\\svchost.exe -k netsvcs-p -s Winmgmt","source_process_path":"C:\\Windows\\SysWOW64\\wbem\\WMIC.exe","process_md5":"cd10cb894be2128fca0bf0e2b0c27c16","wmi_consumer_destination":null,"process_path":"C:\\Windows\\System32\\svchost.exe","custom_group_paths":null,"process_parent_name":"services.exe","source_thread_id":"7376","process_parent_command_line":"C:\\Windows\\system32\\services.exe","wmi_consumer_type":null,"process_id":"3844","gid":"2764919352711971301","process_parent_path":"C:\\Windows\\System32\\services.exe","mid":"b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1","process_user":"NT AUTHORITY\\SYSTEM","process_parent_original_name":"services.exe","mac":"00-50-56-80-49-81","wmi_operation":null,"wmi_namespace":null,"source_process_name":"WMIC.exe","process_original_name":"svchost.exe","source_thread_module_path":"C:\\Windows\\SysWOW64\\wbem\\WMIC.exe","source_process_guid":"f7cb4bdf49ce531e5b6f717bace5a04e","process_sign":"Microsoft Windows Publisher","timestamp":1657183970506,"computer_name":"DESKTOP-AACOVHR","report_ip":"10.41.1.142","wmi_filter_wql":"instance of __PARAMETERS{Access = NULL;Description= \"test15\";MaximumAllowed = 3;Name = \"TestShareName15\";Password = NULL;Path = \"c:\\\\test15\";Type = 0;};","process_parent_sign":"Microsoft Windows Publisher","source_process_id":"8156","source_process_command_line":"WMIC SHARE CALL Create \"\",\"test15\",\"3\",\"TestShareName15\",\"\",\"c:\\test15\",0","process_internal_name":"svchost.exe","execute_method_name":"Win32_Share::Create"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc2bf101c009de6" |
| group_name | string | 终端分组 | "liujp" |
| mid | string | 终端唯一标志 | "435b3d449542b76b80b759126277a723539449f845863a7b53fb8271679c7235" |
| mac | string | MAC 地址 | "00-0C-29-C0-99-5D" |
| computer_name | string | 计算机名称 | "DESKTOP- B82QDP7" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "192.168.202.139" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627459471459 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "1715985- 50bf1fd105d1dbca9fd 757afd8dc41ff" |
| process_guid | string | 进程GUID | "e9642d7835c8b977eaa74c47e838f107" |
| process_name | string | 进程名称 | "powershell.exe" |
| process_id | string | 进程PID | "10964" |
| process_path | string | 进程路径 | "C:\Windows\System 32\WindowsPowerShell\v1.0\powershell.exe " |
| process_md5 | string | 进程MD5 | "cda48fc75952ad12d99e526d0b6bf70a" |
| process_sha1 | string | 进程SHA1 | "36c5d12033b2eaf251bae61c00690ffb17fddc87" |
| process_user | string | 进程用户名称 | "DESKTOP- B82QDP7\test" |
| process_original_name | string | 进程原始文件名 | "PowerShell.EXE" |
| process_parent_name | string | 父进程名称 | "explorer.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\explorer .exe" |
| process_parent_command_line | string | 父进程命令行 | "C:\Windows\Explorer.EXE" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft Windows" |
| process_parent_internal_name | string | 父进程内部名称 | "explorer" |
| process_parent_original_name | string | 父进程原始文件名 | "EXPLORER.EXE" |
| process_sign | string | 进程签名 | "Microsoft Windows" |
| process_internal_name | string | 内部名称 | "POWERSHELL" |
| process_command_line | string | 进程命令行 | "\"C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe\" " |
| event_date_creation | long | 事件创建时间 | 1627459471002 |
| wmi_operation | string | wmi 操作 | "modified" |
| wmi_namespace | string | 操作wmi 名称空间 | "ROOT\\subscription" |
| wmi_filter_name | string | filter名称 | null |
| wmi_filter_wql | string | wmi 执行的wql语句 | null |
| wmi_wql_extend | string | wmi 执行扩展信息 | null |
| execute_method_type | string | wmi 执行的方法类型 | null |
| execute_method_name | string | wmi 执行的方法名 | "Win32_Share::Create " |
| source_process_path | string | 来源进程路径 | "C:\\Windows\\SysW OW64\\wbem\\WMIC .exe" |
| source_process_command_line | string | 来源进程命令行参数 \"\",\"test15\",\"3\",\"TestShareName15\",\"\" ,\"c:\\test15\",0" | "WMIC SHARE CALL Create |
| source_process_md5 | string | 来源进程md5 | "e2de6500de1148c7f6027ad50ac8b891" |
| source_process_guid | string | 来源进程guid | "f7cb4bdf49ce531e5b 6f717bace5a04e" |
| source_process_name | string | 来源进程名 | "WMIC.exe" |
| source_process_id | int64 | 来源进程id | "8156" |
| source_thread_module_path | string | 来源执行线程模块路径 | "C:\\Windows\\SysW OW64\\wbem\\WMIC .exe" |
| source_thread_id | int64 | 来源执行线程id | "7376" |
| wmi_consumer_name | string | consumer名称 | "ServiceggConsumer" |
| wmi_consumer_type | string | consumer执行方式 | "LogFileEventConsumer" |
| wmi_consumer_destination | string | 执行命令 | "C:\Log.log" |
| event_type | string | 操作类型 wmi_filter(wmi 过滤事件) wmi_consumers(wmi 消费事件) wmi_binding(wm 绑定事件 ， wmi_consumers 绑定到 wmi_consumers 绑定到 | "wmi_consumers" |


wmi_consumers 绑定到
wmi_filter)
wmi_execute（wmi 执行）

#### 4.8.14 驱动文件加载（driver_loaded）

日志格式示例:

```json
{"file_version":"10.0.0.2212","file_path":"c:\\program files (x86)\\qianxin\\tianqing\\hookbase\\x64\\ghcore64.sys","process_id":"4","gid":"4bc2bf101c009de6","process_sha1":null,"process_parent_internal_name":null,"process_parent_path":null,"event_date_creation":1627630700282,"mid":"28dcdf4bf976f063bbfb841f608c83335950b5022d5f50abb5510ef9a0ad3fea","process_parent_original_name":null,"process_user":null,"asset_id":"100103","type":"driver_loaded","uuid":"5B190751-B674-4F19-851F-37D89C8131D3","client_id":"8489699-6ae4f1dbe890f14c52cc922c832fb0cc","mac":"00-0C-29-1F-D4-15","asset_oid":"2643739354052240311","event_type":"driver_loaded","process_guid":null,"file_md5":"1a30b636d75eb931b1cddbaaba3d203b","process_name":null,"process_original_name":null,"file_product_name":"QI-ANXIN Tianqing","file_company_name":"Qi An Xin Group","process_sign":null,"file_sign_status":"1","timestamp":1627630700320,"computer_name":"Test-PC","report_ip":"192.168.202.137","group_name":"liujp","file_name":"ghcore64.sys","ip":"192.168.129.0","file_is_signed":"1","file_sign":"Qi An Xin Technology Group Inc.","process_command_line":null,"process_parent_sign":null,"process_internal_name":null,"file_original_name":"GHCore.sys","file_description":"Qimee DLP 3.0 (QM Hook System Driver for X64)","process_md5":null,"process_path":null,"custom_group_paths":null,"process_parent_name":null,"process_parent_command_line":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc2bf101c009de6" |
| group_name | string | 终端分组 | "liujp" |
| mid | string | 终端唯一标志 | "28dcdf4bf976f063bbfb841f608c83335950b 5022d5f50abb5510ef9a0ad3fea" |
| mac | string | MAC 地址 | "00-0C-29-1F-D4-15" |
| computer_name | string | 计算机名称 | "Test-PC" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "192.168.202.137" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627630700320 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "8489699- 6ae4f1dbe890f14c52cc922c832fb0cc" |
| process_guid | string | 进程GUID | null |
| process_name | string | 进程名称 | null |
| process_id | string | 进程PID | "4" |
| process_path | string | 进程路径 | null |
| process_md5 | string | 进程MD5 | null |
| process_sha1 | string | 进程SHA1 | null |
| process_user | string | 进程用户名称 | null |
| process_original_name | string | 进程原始文件名 | null |
| process_parent_name | string | 父进程名称 | null |
| process_parent_path | string | 父进程全路径 | null |
| process_parent_command_line | string | 父进程命令行 | null |
| process_parent_sign | string | 父进程文件签名 | null |
| process_parent_internal_name | string | 父进程内部名称 | null |
| process_parent_original_name | string | 父进程原始文件名 | null |
| process_sign | string | 进程签名 | null |
| process_internal_name | string | 内部名称 | null |
| process_command_line | string | 进程命令行 | null |
| event_date_creation | long | 事件创建时间 | 1627630700282 |
| file_version | string | 加载驱动版本 | "10.0.0.2212" |
| file_description | string | 加载驱动描述信息 | "Qimee DLP 3.0 (QM Hook System Driverfor X64)" |
| file_product_name | string | 加载驱动产品名称 | "QI-ANXIN Tianqing" |
| file_company_name | string | 加载驱动公司名称 | "Qi An Xin Group" |
| file_original_name | string | 加载驱动原始名称 | "GHCore.sys" |
| file_internal_name | string | 加载驱动内部名称 | |
| file_name | string | 文件名称 | "ghcore64.sys" |
| file_is_signed | string | 驱动是否签名 "1"：签名 “0”：无签名 | "1" |
| file_sign | string | 驱动签名 | "Qi An XinTechnology GroupInc." |
| file_sign_status | string | 驱动签名状态 "1"：签名有效 “0”：签名无效 | "1" |
| file_path | string | 驱动全路径 | "c:\program files (x86)\qianxin\tianqing \hookbase\x64\ghcore 64.sys" |
| file_md5 | string | 文件md5 | "1a30b636d75eb931b 1cddbaaba3d203b" |
| event_type | string | 操作类型 | "driver_loaded" |



#### 4.8.15 映像文件加载（image_loaded）

日志格式示例:

```json
{"file_version":"4.8.4084.0","file_path":"c:\\windows\\assembly\\nativeimages_v4.0.30319_64\\system.runtbff93e24#\\8099c314d35599129a5651cfaeb4f4c7\\system.runtime.interopservices.windowsruntime.ni.dll","process_id":"9696","gid":"4bc0a7a7f00090fd","process_sha1":"b3aa970655eb8483d7ef84783b492e3328d9a3a5","process_parent_internal_name":"RuntimeBroker.exe","process_parent_path":"C:\\Windows\\System32\\RuntimeBroker.exe","event_date_creation":1627043502635,"mid":"c468ce2d79f22825e228748aa0fed5b28bf6ab93b6e691bd057b2e3901ddb7a1","process_parent_original_name":"RuntimeBroker.exe","process_user":"DESKTOP-9865P4S\\test","asset_id":"100103","type":"image_loaded","uuid":"453DAF97-4277-4E56-A990-3A42C12AB7E0","client_id":"8121280-ae17802f9dd1b594c732684b90819fe4","mac":"00-50-56-80-E0-AF","asset_oid":"2643739354052240311","event_type":"image_loaded","process_guid":"c517f8e0feed92d6e3c2c40a5c4b8947","file_md5":"341602195db33c2ad258653137c3e96a","process_name":"LocalBridge.exe","process_original_name":"LocalBridge.exe","file_product_name":"Microsoft® .NET Framework","file_internal_name":"System.Runtime.InteropServices.WindowsRuntime.dll","file_company_name":"Microsoft Corporation","process_sign":"Microsoft Corporation","file_sign_status":"0","timestamp":1627043503633,"computer_name":"DESKTOP-9865P4S","report_ip":"10.41.4.193","group_name":"审核","file_name":"System.Runtime.InteropServices.WindowsRuntime.ni.dll","ip":"192.168.129.0","file_is_signed":"1","file_sign":null,"process_command_line":"\"C:\\Program Files\\WindowsApps\\Microsoft.MicrosoftOfficeHub_18.2008.12711.0_x64__8wekyb3d8bbwe\\LocalBridge.exe\" /InvokerPRAID: Microsoft.MicrosoftOfficeHub notifications","process_parent_sign":"Microsoft Windows","process_internal_name":"LocalBridge.exe","file_original_name":"System.Runtime.InteropServices.WindowsRuntime.dll","file_description":"System.Runtime.InteropServices.WindowsRuntime.dll","process_md5":"bc4751d8f421de4ff6ee48c6cf63d08e","process_path":"C:\\Program Files\\WindowsApps\\Microsoft.MicrosoftOfficeHub_18.2008.12711.0_x64__8wekyb3d8bbwe\\LocalBridge.exe","custom_group_paths":null,"process_parent_name":"RuntimeBroker.exe","process_parent_command_line":"C:\\Windows\\System32\\RuntimeBroker.exe -Embedding"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc0a7a7f00090fd" |
| group_name | string | 终端分组 | "\u5ba1\u6838" |
| mid | string | 终端唯一标志 | "c468ce2d79f22825e228748aa0fed5b28bf6ab93b6e691bd057b2e3901ddb7a1" |
| mac | string | MAC 地址 | "00-50-56-80-E0-AF" |
| computer_name | string | 计算机名称 | "DESKTOP- 9865P4S" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.4.193" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627043503633 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "8121280- ae17802f9dd1b594c732684b90819fe4" |
| process_guid | string | 进程GUID | "c517f8e0feed92d6e3c2c40a5c4b8947" |
| process_name | string | 进程名称 | "LocalBridge.exe" |
| process_id | string | 进程PID | "9696" |
| process_path | string | 进程路径 | "C:\ProgramFiles\WindowsApps\ |
| process_md5 | string | 进程MD5 | "bc4751d8f421de4ff6ee48c6cf63d08e" |
| process_sha1 | string | 进程SHA1 | "b3aa970655eb8483d 7ef84783b492e3328d 9a3a5" |
| process_user | string | 进程用户名称 | "DESKTOP- 9865P4S\test" |
| process_original_name | string | 进程原始文件名 | "LocalBridge.exe" |
| process_parent_name | string | 父进程名称 | "RuntimeBroker.exe" |
| process_parent_path | string | 父进程全路径 | "C:\Windows\System 32\RuntimeBroker.exe " |
| process_parent_command_line | string | 父进程命令行 | "C:\Windows\System 32\RuntimeBroker.exe -Embedding" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft Windows" |
| process_parent_internal_name | string | 父进程内部名称 | "RuntimeBroker.exe" |
| process_paren | string | 父进程原始文件名 | "RuntimeBroker.exe" |
| process_sign | string | 进程签名 | "MicrosoftCorporation" |
| process_internal_name | string | 内部名称 | "LocalBridge.exe" |
| process_command_line | string | 进程命令行 | "\"C:\\ProgramFiles\\WindowsApps\\ Microsoft.MicrosoftOfficeHub_18.2008.12711.0_x64__8wekyb3d 8bbwe\\LocalBridge.exe\" /InvokerPRAID: Microsoft.MicrosoftOfficeHubnotifications" |
| event_date_creation | long | 事件创建时间 | 1627043502635 |
| file_version | string | 加载dll 版本 | "4.8.4084.0" |
| file_description | string | 加载dll 描述信息 | "System.Runtime.InteropServices.WindowsRuntime.dll" |
| file_product_name | string | 加载dll 产品名称 | "Microsoft® .NET Framework" |
| file_company_name | string | 加载dll 公司名称 | "MicrosoftCorporation" |
| file_original_name | string | 加载dll 原始名称 | "System.Runtime.InteropServices.Windows |
| file_internal_name | string | 加载dll 内部名称 | "System.Runtime.InteropServices.WindowsRuntime.dll" |
| file_name | string | 文件名称 | "System.Runtime.InteropServices.WindowsRuntime.ni.dll" |
| file_is_signed | string | dll 是否签名 "1"：签名 “0”：无签名 | "1" |
| file_sign | string | 映像签名 | null |
| file_sign_status | string | 映像签名状态 "1"：签名有效 “0”：签名无效 | "1" |
| file_path | string | 加载dll 全路径 | "c:\windows\assembly \nativeimages_v4.0.30319_64\system.runtbff 93e24#\8099c314d35599129a5651cfaeb4f4c7\system.runtime.interopservices.windowsruntime.ni.dll" |
| file_md5 | string | 文件md5 | "341602195db33c2ad 258653137c3e96a" |
| event_type | string | 操作类型 | "image_loaded" |



#### 4.8.16 无文件脚本执行（memory_script_action）

日志格式示例:

```json
{"url_context":null,"file_path":null,"operation_memory_alloc_type":"0","execute_method_argc":"3","script_file_context":"Sub process_create()\r\nSet WSHShell = CreateObject(\"WScript.Shell\")\r\n' IWshShell.Run\r\nWSHShell.Run \"ipconfig.exe\"\r\n\r\n' IWshShell.Exec\r\nWSHShell.Exec \"ipconfig.exe\"\r\n\r\n' IShellDispatch.ShellExecute\r\nSet ShellApp = CreateObject(\"Shell.Application\")\r\nShellApp.ShellExecute \"ipconfig.exe\"\r\n\r\n' ISWbemObjectEx.Create\r\nGetObject(\"winmgmts:\\\\.\\root\\cimv2:Win32_Process\").Create \"ipconfig.exe\"\r\nEnd Sub\r\n\r\nSub process_file()\r\n' _Stream.SaveToFile\r\nSetbs = CreateObject(\"ADODB.Stream\")\r\nbs.Type = 1\r\nbs.Open\r\nbs.SaveToFi","target_process_name":null,"process_sha1":"c2326cc50a739d3bc512bb65a24d42f1cde745c9","process_parent_internal_name":"cmd","event_date_creation":1657184105386,"asset_id":"2764919164756821150","client_id":"1505247-5135d4dc97d46f450fe21e09427bf918","asset_oid":"2715651939760080161","script_file_path":null,"target_process_command_line":null,"execute_method_args":"{\"args0\":\"GET\",\"args1\":\"http://mail.baidu.com/file/pay/typeword13.doc\",\"args2\":\"false\"}","event_type":"vbscript","process_guid":"597340c2dfe17e8cf13bced24206608b","file_md5":null,"process_name":"wscript.exe","target_process_md5":null,"operation_memory_size":"0","execute_method_type":null,"module_method_name":null,"group_name":"全网计算机","ip":"10.41.1.142","operation_memory_protection":"0","process_command_line":"wscript.exe C:\\vbscript\\1.vbs","target_process_path":null,"target_process_sign":null,"process_md5":"ff00e0480075b095948000bdc66e81f0","process_path":"C:\\Windows\\SysWOW64\\wscript.exe","custom_group_paths":null,"process_parent_name":"cmd.exe","office_rels_xml":null,"process_parent_command_line":"CMD.exe /c wscript.exe C:\\vbscript\\1.vbs","process_id":"9928","gid":"2764919352711971301","process_granted_access":"0","process_parent_path":"C:\\Windows\\SysWOW64\\cmd.exe","mid":"b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1","process_parent_original_name":"Cmd.Exe","process_user":null,"module_file_path":null,"mac":"00-50-56-80-49-81","target_thread_id":"0","process_original_name":"wscript.exe","script_file_md5":"8e89c122c648aafbf90c35d869c1ac76","process_sign":"Microsoft Windows","timestamp":1657184106843,"computer_name":"DESKTOP-AACOVHR","operation_memory_data":null,"report_ip":"10.41.1.142","executed_command_line":null,"file_name":null,"process_parent_sign":"Microsoft Windows","operation_memory_address":"0","process_internal_name":"wscript.exe","execute_method_name":"IWinHttpRequest.Open","type":"memory_script_action"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bc0a7a7f00090fd" |
| group_name | string | 终端分组 | "\u5ba1\u6838" |
| mid | string | 终端唯一标志 | "c468ce2d79f22825e228748aa0fed5b28bf6ab93b6e691bd057b2e3901ddb7a1" |
| mac | string | MAC 地址 | "00-50-56-80-E0-AF" |
| computer_name | string | 计算机名称 | "DESKTOP- 9865P4S" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.4.193" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627043503633 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "8121280- ae17802f9dd1b594c732684b90819fe4" |
| process_guid | string | 进程GUID | "597340c2dfe17e8cf13bced24206608b" |
| process_name | string | 进程名称 | "wscript.exe" |
| process_id | int64 | 进程PID | "9928" |
| process_path | string | 进程路径 | "C:\\Windows\\SysW OW64\\wscript.exe" |
| process_md5 | string | 进程MD5 | "ff00e0480075b095948000bdc66e81f0" |
| process_sha1 | string | 进程SHA1 | "c2326cc50a739d3bc512bb65a24d42f1cde745c9" |
| process_user | string | 进程用户名称 | null |
| process_original_name | string | 进程原始文件名 | "wscript.exe" |
| process_parent_name | string | 父进程名称 | "cmd.exe" |
| process_parent_path | string | 父进程全路径 | "C:\\Windows\\SysW OW64\\cmd.exe" |
| process_parent_command_line | string | 父进程命令行 | "CMD.exe /cwscript.exeC:\\vbscript\\1.vbs" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft Windows" |
| process_parent_internal_name | string | 父进程内部名称 | "cmd" |
| process_parent_original_name | string | 父进程原始文件名 | "Cmd.Exe" |
| process_sign | string | 进程签名 | "Microsoft Windows" |
| process_internal_name | string | 内部名称 | "wscript.exe" |
| process_command_line | string | 进程命令行 | "wscript.exe C:\\vbscript\\1.vbs" |
| event_date_creation | int64 | 事件创建时间 | 1657184105386 |
| execute_method_type | string | 执行的方法类型 | null |
| execute_method_name | string | 执行的方法名 | "IWinHttpRequest.Open" |
| execute_method_argc | int32 | 参数个数 | "3" |
| execute_method_args | string | 执行方法参数以Json格式上报 | "{\"args0\":\"GET\",\" args1\":\"http://mail.baidu.com/file/pay/typeword13.doc\",\"args2\ ":\"false\"}" |
| script_file_context | string | 脚本内容 | "Subprocess_create()\r\nSet WSHShell = CreateObject(\"WScript.Shell\")\r\n' IWshShell.Run\r\nWS HShell.Run \"ipconfig.exe\"\r\n\r\n ' IWshShell.Exec\r\nW SHShell.Exec \"ipconfig.exe\"\r\n\r\n ' IShellDispatch.ShellExecute\r\nSetShellApp = CreateObject(\"Shell. Application\")\r\nShellApp.ShellExecute \"ipconfig.exe\"\r\n\r\n ' ISWbemObjectEx.Create\r\nGetObject(\"wi |
| script_file_path | string | 脚本文件路径 | null |
| script_file_md | string | 脚本文件MD5 | "8e89c122c648aafbf90c35d869c1ac76" |
| file_name | string | Office文件名 | null |
| file_path | string | Ooffice文件路径 | null |
| file_md5 | string | Ofice文件MD5 | null |
| office_rels_xml | string | Ofice解压后relsdata目录的 xml 模板内容 | null |
| target_process_path | string | 目标进程路径 | null |
| target_process_md5 | string | 目标进程MD5 | null |
| target_process_sign | string | 目标进程签名 | null |
| target_process_name | string | 目标进程名 | null |
| target_process_command_line | string | 目标进程命令行 | null |
| executed_command_line | string | 执行的命令 | null |
| url_context | string | 访问的url | null |
| operation_memory_address | int64 | 内存地址 | "0" |
| operation_memory_size | int64 | 内存大小 | "0" |
| operation_memory_alloc_type | int64 | 内存分配方式 | "0" |
| operation_memory_protection | int64 | 内存权限（读写执行） | "0" |
| operation_memory_data | string | 内存数据 | null |
| target_thread_id | int64 | 目标线程id | "0" |
| module_file_path | string | 加载的模块路径 | null |
| module_method_name | string | 加载模块内方法名 | null |
| process_granted_access | int64 | 访问进程权限 | "0" |
| event_type | string | 操作类型 powershell（powershell 脚本执行） word_macro（word宏执行） excel_macro（excel 宏执行） wps_macro(wps宏执行) vbscript（vb） javascript（js） | "vbscript" |
| type | string | 日志类型 | memory_script_action |


#### 4.8.17 内网横向渗透（lateral_movement）

日志格式示例:

```json
{"file_path":null,"source_process_md5":null,"target_process_name":"cmd","process_sha1":"f1e36e0e34276a5015040780e14b58efd1112b76","process_parent_internal_name":"services.exe","task_next_time":"0","event_date_creation":1657184216529,"device_type":null,"asset_id":"2764919164756821150","client_id":"1505247-5135d4dc97d46f450fe21e09427bf918","asset_oid":"2715651939760080161","target_process_command_line":" ","event_type":"lateral_movement_psexec","process_guid":"b253eeb2be2c7b4dd1296974027b9ef9","src_ip_host":null,"file_md5":null,"process_name":"boomsvc.exe","target_process_md5":null,"service_path":null,"wmi_wql_extend":null,"execute_method_type":null,"task_flag":"0","group_name":"全网计算机","service_name":null,"ip":"10.41.1.142","registry_value_type":"0","process_command_line":"C:\\Windows\\boomsvc.exe","target_process_path":"cmd","source_process_path":null,"target_process_sign":null,"process_md5":null,"process_path":"C:\\Windows\\boomsvc.exe","registry_value_details_new":null,"custom_group_paths":null,"process_parent_name":"services.exe","process_parent_command_line":"C:\\Windows\\system32\\services.exe","task_name":null,"process_id":"9204","src_ip_addr":null,"gid":"2764919352711971301","process_parent_path":"C:\\Windows\\System32\\services.exe","mid":"b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1","process_parent_original_name":"services.exe","process_user":null,"mac":"00-50-56-80-49-81","task_create_time":"0","source_process_name":null,"process_original_name":"psexesvc.exe","source_process_guid":null,"registry_key_path":null,"process_sign":"Microsoft Corporation","executed_command_type":null,"timestamp":1657184218102,"computer_name":"DESKTOP-AACOVHR","report_ip":"10.41.1.142","executed_command_line":null,"task_command":null,"wmi_filter_wql":null,"process_parent_sign":"Microsoft Windows Publisher","source_process_id":"10708","source_process_command_line":null,"all_share_path":null,"process_internal_name":"PsExec Service Host","registry_value_details":null,"execute_method_name":"PsExec","registry_value_name":null,"task_sign":null,"type":"lateral_movement"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "2764919352711971301" |
| group_name | string | 终端分组 | "\u5168\u7f51\u8ba1\ u7b97\u673a" |
| mid | string | 终端唯一标志 | "b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1" |
| mac | string | MAC 地址 | "00-50-56-80-49-81" |
| computer_name | string | 计算机名称 | "DESKTOP- AACOVHR" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.1.142" |
| ip | string | 终端通信 IPV4地址 | "10.41.1.142" |
| timestamp | long | 日志上报时间 | 1657184218102 |
| asset_oid | string | 资产组织id | "2715651939760080161" |
| asset_id | string | 资产id | "2764919164756821150" |
| client_id | string | 终端设备标识 | "1505247- 5135d4dc97d46f450fe 21e09427bf918" |
| process_guid | string | 进程GUID | "b253eeb2be2c7b4dd |
| process_name | string | 进程名称 | "boomsvc.exe" |
| process_id | int64 | 进程PID | "9204" |
| process_path | string | 进程路径 | "C:\\Windows\\boomsvc.exe" |
| process_md5 | string | 进程MD5 | null |
| process_sha1 | string | 进程SHA1 | "f1e36e0e34276a5015040780e14b58efd1112b76" |
| process_user | string | 进程用户名称 | null |
| process_original_name | string | 进程原始文件名 | "psexesvc.exe" |
| process_parent_name | string | 父进程名称 | "services.exe" |
| process_parent_path | string | 父进程全路径 | "C:\\Windows\\System32\\services.exe" |
| process_parent_command_line | string | 父进程命令行 | "C:\\Windows\\system 32\\services.exe" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft WindowsPublisher" |
| process_parent_internal_name | string | 父进程内部名称 | "services.exe" |
| process_parent_original_name | string | 父进程原始文件名 | "services.exe" |
| process_sign | string | 进程签名 | "MicrosoftCorporation" |
| process_internal_name | string | 内部名称 | "PsExec ServiceHost" |
| process_command_line | string | 进程命令行 | "C:\\Windows\\boomsvc.exe" |
| event_date_creation | int64 | 事件创建时间 | 1657184216529 |
| wmi_filter_wql | string | wmi 执行的wql语句 | null |
| wmi_wql_extend | string | wmi 执行扩展信息 | null |
| execute_method_type | string | 执行的方法类型 | null |
| execute_method_namesrc_ip_addr | string | 执行的方法名 sting | "PsExec" 攻击源ip null |
| source_process_path | string | 来源进程路径 | null |
| source_process_command_line | string | 来源进程命令行参数 | null |
| source_process_md5 | string | 来源进程MD5 | null |
| source_process_guid | string | 来源进程GUID | null |
| source_process_name | string | 来源进程名 | null |
| source_process_id | int64 | 来源进程id | "10708" |
| task_name | string | 计划任务名 | null |
| task_command | string | 计划任务执行命令 | null |
| task_sign | string | 计划任任务author名 | null |
| task_flag | int32 | 计划任务标识 | "0" |
| task_next_time | int64 | 下次启动时间 | "0" |
| task_create_time | int64 | 创建时间 | "0" |
| service_name | string | 服务名称 | null |
| service_path | string | 服务路径 | null |
| execute_method_name | string | 服务操作方式 | "PsExec" |
| registry_key_path | string | 注册表_项路径 | null |
| registry_value_name | string | 注册表_值名称 | null |
| registry_value_type | int64 | 注册表_数据类型 | "0" |
| registry_value_details | string | 注册表_数据 | null |
| registry_value_details_new | string | 注册表新值 | null |
| target_process_command_li | string | 目标进程命令行 | " " |
| target_process_name | string | 目标进程名 | "cmd" |
| target_process_md5 | string | 目标进程MD5 | null |
| target_process_path | string | 目标进程路径 | "cmd" |
| target_process_sign | string | 目标进程签名 | null |
| src_ip_host | string | 攻击源主机名 | null |
| executed_command_line | string | 执行的命令 | null |
| executed_command_type | string | 命令类型 | null |
| file_path | string | 共享文件路径 | null |
| file_md5 | string | 共享文件MD5 | null |
| device_type | string | 共享文件的设备类型 | null |
| all_share_path | string | 所有共享路径 | null |
| event_type | string | 操作类型 lateral_movement_wmi （wmi 执行） lateral_movement_scheduler_task（计划任务创建/执行） lateral_movement_services（远程服务项创建/修改/删除） lateral_movement_registry（远 程注册表键值设置） lateral_movement_registry（远 程注册表键值设置） | "lateral_movement_psexec" |


lateral_movement_registry（远
程注册表键值设置）
lateral_movement_psexec（ps
执行）
lateral_movement_winrm
（winrm执行）
lateral_movement_smb_file（共
享文件创建）
lateral_movement_dcom_execut
e（dcom 执行）
type string 日志类型 "lateral_movement"

#### 4.8.18 内存执行事件（memory_shield）

日志格式示例:

```json
{"target_thread_module_path":null,"process_files_chain":"[12604]ApimonTestProx64.exe|[8252]cmd.exe|[5848]explorer.exe","target_process_name":null,"process_sha1":"7c2afc593ddb160ba506fabb1a4ba3597dda7811","process_parent_internal_name":"cmd","event_date_creation":1658748263000,"asset_id":"2742733777208869707","type":"memory_shield","uuid":"F48E4948-8C0F-4911-9B93-B8CEC7EEE535","client_id":"0687470-da924c6481ea953c9f99204dbc3c9286","asset_oid":"2715651939760080161","target_process_command_line":null,"domain_name":null,"spoofing_parent_id":"0","event_type":"create_shellcode_thread","process_guid":"4781c0c66def038ece69140dea95f29e","spoofing_parent_md5":null,"process_name":"ApimonTestProx64.exe","target_process_md5":null,"target_thread_module_md5":null,"operation_memory_size":"0","spoofing_parent_path":null,"apcroutine_address":"0","execute_method_type":"CreateShellCodeThread","module_method_name":null,"group_name":"edr","ip":"10.41.0.177","operation_memory_protection":"0","stack_module_path":"C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\80001\\CreateShellCodeThread\\ApimonTestProx64.exe","module_base_address":"0","suspect_stack_address":"0","process_command_line":"ApimonTestProx64.exe /CreateShellCodeThread","target_process_path":null,"suspect_stack_protection":"0","target_thread_address":"2191007940608","stack_module_md5":"a09d091dc8913d32cff407ebe7f9e33b","apcroutine_module_path":null,"target_process_sign":null,"target_thread_protection":"64","process_call_trace":"KERNELBASE.dll+0x355ef|KERNEL32.DLL+0x1b5dd|ApimonTestProx64.exe+0x22c1|ApimonTestProx64.exe+0x5c98|LHShield64+0x554","system_call_ret_address":"0","process_md5":"a09d091dc8913d32cff407ebe7f9e33b","process_path":"C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\80001\\CreateShellCodeThread\\ApimonTestProx64.exe","custom_group_paths":null,"process_parent_name":"cmd.exe","target_process_id":"0","process_parent_command_line":"C:\\WINDOWS\\system32\\cmd.exe /c \"\"C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\80001\\CreateShellCodeThread\\CreateShellCodeThread_x64.bat\" \"","injected_dll_md5":null,"process_id":"12604","gid":"4d3d80265e0001ed","process_parent_path":"C:\\WINDOWS\\system32\\cmd.exe","mid":"e7f53dc7351a15e308e0cc4b70bd7ac15730a10f721f71b4b692186e696891e1","process_parent_original_name":"Cmd.Exe","process_user":null,"module_file_path":null,"mac":"00-50-56-80-86-13","target_thread_id":"0","assembly_type_name":null,"process_original_name":null,"process_sign":null,"timestamp":1658748263252,"computer_name":"DESKTOP-DDCVBG3","operation_memory_data":"4883EC28488D0D1E00000048B850ECF724FE7F0000FFD04883C428FF250000000014EC2A27FE7F0000433A5C55736572735C6C65696C696E5C4465736B746F70","report_ip":"10.41.0.177","process_parent_sign":"Microsoft Windows","injected_dll":null,"process_internal_name":null,"system_call_return_value":null,"execute_method_name":null,"dst_port":"0","module_image_size":"0","module_export_fun":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "2764919352711971301" |
| group_name | string | 终端分组 | "edr" |
| mid | string | 终端唯一标志 | "b8a4d0c0c15dcafa304cfbd4510c9b8ef684087cd4e8cfb2abcb10ccc32b99e1" |
| mac | string | MAC 地址 | "00-50-56-80-49-81" |
| computer_name | string | 计算机名称 | "DESKTOP- AACOVHR" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.1.142" |
| ip | string | 终端通信 IPV4地址 | "10.41.1.142" |
| timestamp | long | 日志上报时间 | 1657184218102 |
| asset_oid | string | 资产组织id | "2715651939760080161" |
| asset_id | string | 资产id | "2764919164756821150" |
| client_id | string | 终端设备标识 | "1505247- 5135d4dc97d46f450fe 21e09427bf918" |
| process_guid | string | 进程GUID | "4781c0c66def038ece 69140dea95f29e" |
| process_name | string | 进程名称 | "ApimonTestProx64.exe" |
| process_id | int64 | 进程PID | "12604" |
| process_path | string | 进程路径 | "C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\ 80001\\CreateShellCodeThread\\ApimonTestProx64.exe" |
| process_md5 | string | 进程MD5 | "a09d091dc8913d32cff407ebe7f9e33b" |
| process_sha1 | string | 进程SHA1 | "7c2afc593ddb160ba506fabb1a4ba3597dda7811" |
| process_user | string | 进程用户名称 | null |
| process_original_name | string | 进程原始文件名 | null |
| process_parent_name | string | 父进程名称 | "cmd.exe" |
| process_parent_path | string | 父进程全路径 | "C:\\WINDOWS\\system32\\cmd.exe" |
| process_parent_command_line | string | 父进程命令行 | "C:\\WINDOWS\\system32\\cmd.exe /c \"\"C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\80001\\CreateShellCodeThread\\CreateShellCodeThread_x64. bat\" \"" |
| process_parent_sign | string | 父进程文件签名 | "Microsoft Windows" |
| process_parent_internal_name | string | 父进程内部名称 | "cmd" |
| process_parent_original_name | string | 父进程原始文件名 | "Cmd.Exe" |
| process_sign | string | 进程签名 | null |
| process_internal_name | string | 内部名称 | null |
| process_command_line | string | 进程命令行 xe /CreateShellCodeThread" | "ApimonTestProx64.e |
| event_date_creation | int64 | 事件创建时间 | 1658748263000 |
| process_call_trace | string | 进程调用堆栈 | "KERNELBASE.dll+ 0x355ef\|KERNEL32. DLL+0x1b5dd\|ApimonTestProx64.exe+0x22c1\|ApimonTestProx64.exe+0x5c98\|LHShield64+0x554" |
| process_files_chain | string | 进程文件来源描述 | "[12604]ApimonTestProx64.exe\|[8252]cmd. exe\|[5848]explorer.exe" |
| execute_method_type | string | 执行的方法类型 | "CreateShellCodeThread" |
| execute_method_name | string | 执行的方法名 | null |
| target_process_sign | string | 目标进程签名 | null |
| target_process_name | string | 目标进程名 | null |
| target_process_path | string | 目标进程路径 | null |
| target_process_md5 | string | 目标进程md5 | null |
| target_process | int64 | 目标进程id | "0" |
| target_process_command_line | string | 目标进程命令行 | null |
| operation_memory_address | int64 | 内存地址 | "430183985152" |
| operation_memory_size | int64 | 内存大小 | "0" |
| operation_memory_protection | int64 | 内存权限（读写执行） | "0" |
| operation_memory_data | string | 内存数据 | "4883EC28488D0D1E00000048B850ECF724FE7F0000FFD04883C428FF250000000014EC2A27FE7F0000433A5C55736572735C6C65696C696E5C4465736B746F70" |
| target_thread_id | int64 | 目标线程id | "0" |
| target_thread_address | int64 | 目标线程地址 | "2191007940608" |
| target_thread_protection | int64 | 目标线程地址属性 | "64" |
| target_thread_module_md5 | string | 目标线程所在模块文件 md5 | null |
| target_thread_ | string | 目标线程所在模块文件路径 | null |
| injected_dll | string | 被注入dll 路径 | null |
| injected_dll_md5 | string | 被注入dll 文件dm5 | null |
| suspect_stack_address | int64 | 可疑的栈地址 | "0" |
| suspect_stack_protection | int64 | 可疑栈内存权限（读写执行） | "0" |
| stack_module_path | string | 进程调用栈第一个非系统模块路径 | "C:\\Users\\Administrator\\Downloads\\80001\\LHTEST\\80001\\ 80001\\CreateShellCodeThread\\ApimonTestProx64.exe" |
| stack_module_md5 | string | 进程调用栈第一个非系统模块 MD5 | "a09d091dc8913d32cff407ebe7f9e33b" |
| apcroutine_module_path | string | apc注入调用地址所在模块 | null |
| apcroutine_address | int64 | apc注入调用地址 | "0" |
| module_file_path | string | 加载的模块路径 | null |
| module_base_address | int64 | 模块加载后地址 | "0" |
| module_export_fun | string | 加载模块导出函数名 | null |
| module_image_size | int64 | 模块加载后内存大小 | "0" |
| assembly_type_name | string | donet 组件名字 | null |
| module_method_name | string | 加载模块内方法名 | null |
| system_call_return_value | string | syscall 返回值 | null |
| system_call_ret_address | int64 | syscall 返回后执行的地址 | "0" |
| spoofing_parent_id | int64 | 父进程欺骗的id | "0" |
| spoofing_parent_path | string | 父进程欺骗路径 | null |
| spoofing_parent_md5 | string | 父进程欺骗MD5 | null |
| domain_name | string | 网络相关api 执行的目标参数， | null |
| dst_port | int64 | 目标端口 | "0" |
| event_typesuspect_create_process_stackuser_remote_apc_attemptload_library_from_shellcodeblock_non_microsoft_binariessuspect_create_process_stackuser_remote_apc_attemptload_library_from_shellcodeblock_non_microsoft_binaries | string | 操作类型 create_remote_shellcode_thread （当前进程向其他远程进程创建执行Shellcode代码线程行为 ） remote_injected_dll（当前进程向其他远程进程创建注入 DLL 线程） suspect_create_thread_stack（当 前进程向其他远程进程创建线 程的调用堆栈中包含可疑地 址） （当前进程在创建进程的操作 调用堆栈中包含可疑地址） create_thread_reflective_dll（当 前进程执行创建线程的地址为 反射注入操作） create_shellcode_thread（ 当 前进程创建执行Shellcode代码 线程行为） user_remote_apc_injected（当 前进程向其他远程进程发起 APC 注入并调 LoadLibrary注 入DLL） （ 当前进程向其他远程进 程发起APC 注入代码） process_injected_shellcode（当 前进程对其他远程进程发现注 入代码的可疑行为） process_hollowing_detected（当 前进程发生ProcessHollowing 注入行为） thread_execution_hijacking（当 前进程向其他远程进程发起线 程执行劫持行为） （当前进程加载模块调用堆栈 来存在Shellcode地址） dll_injected（ 当前进程发现 存在被外部进程注入 DLL行 为） process_herpaderping（当前进 程发生ProcessHerpaderping注 入行为） process_doppelganging（当前进 程发生ProcessDoppelganging 注入行为） lsass_credentials（当前进程发 现操作远程lsass.exe进程内存 可疑行为） memory_load_pe（当前进程发 现内存加载PE可疑行为） network_from_shellcode（当前 进程调用网络API调用堆栈里 存在Shellcode地址） remote_allocate_executed（当前 进程对其他远程进程进行申请 可执行内存的可疑行为） dotnet_load（当前进程发生内 存加载.NET程序集可疑行为） direct_systemcall（检测当前进 程发生直接调用syscall 或 sysenter绕过ntdll 使用 NT函 数(仅支持Win7 及以上 x64 系 统)） parent_process_spoofing（当前 进程发生创建父进程欺骗的子 进程） （当前进程发生创建子进程， 并限定该子进程只能加载有 MicroSoft签名的 DLL 模块 type string 日志类型 "memory_shield" 前进程向其他远程进程创建线 程的调用堆栈中包含可疑地 址） （当前进程在创建进程的操作 调用堆栈中包含可疑地址） create_thread_reflective_dll（当 前进程执行创建线程的地址为 反射注入操作） create_shellcode_thread（ 当 前进程创建执行Shellcode代码 线程行为） user_remote_apc_injected（当 前进程向其他远程进程发起 APC 注入并调 LoadLibrary注 入DLL） （ 当前进程向其他远程进 程发起APC 注入代码） process_injected_shellcode（当 前进程对其他远程进程发现注 入代码的可疑行为） process_hollowing_detected（当 前进程发生ProcessHollowing 注入行为） thread_execution_hijacking（当 前进程向其他远程进程发起线 程执行劫持行为） （当前进程加载模块调用堆栈 来存在Shellcode地址） dll_injected（ 当前进程发现 存在被外部进程注入 DLL行 为） process_herpaderping（当前进 程发生ProcessHerpaderping注 入行为） process_doppelganging（当前进 程发生ProcessDoppelganging 注入行为） lsass_credentials（当前进程发 现操作远程lsass.exe进程内存 可疑行为） memory_load_pe（当前进程发 现内存加载PE可疑行为） network_from_shellcode（当前 进程调用网络API调用堆栈里 存在Shellcode地址） remote_allocate_executed（当前 进程对其他远程进程进行申请 可执行内存的可疑行为） dotnet_load（当前进程发生内 存加载.NET程序集可疑行为） direct_systemcall（检测当前进 程发生直接调用syscall 或 sysenter绕过ntdll 使用 NT函 数(仅支持Win7 及以上 x64 系 统)） parent_process_spoofing（当前 进程发生创建父进程欺骗的子 进程） （当前进程发生创建子进程， 并限定该子进程只能加载有 MicroSoft签名的 DLL 模块 type string 日志类型 "memory_shield" | "create_shellcode_thread" |


前进程向其他远程进程创建线
程的调用堆栈中包含可疑地
址）
suspect_create_process_stack
（当前进程在创建进程的操作
调用堆栈中包含可疑地址）
create_thread_reflective_dll（当
前进程执行创建线程的地址为
反射注入操作）
create_shellcode_thread（ 当
前进程创建执行Shellcode代码
线程行为）
user_remote_apc_injected（当
前进程向其他远程进程发起
APC 注入并调 LoadLibrary注
入DLL）
user_remote_apc_attempt
（ 当前进程向其他远程进
程发起APC 注入代码）
process_injected_shellcode（当
前进程对其他远程进程发现注
入代码的可疑行为）
process_hollowing_detected（当
前进程发生ProcessHollowing


注入行为）
thread_execution_hijacking（当
前进程向其他远程进程发起线
程执行劫持行为）
load_library_from_shellcode
（当前进程加载模块调用堆栈
来存在Shellcode地址）
dll_injected（ 当前进程发现
存在被外部进程注入 DLL行
为）
process_herpaderping（当前进
程发生ProcessHerpaderping注
入行为）
process_doppelganging（当前进
程发生ProcessDoppelganging
注入行为）
lsass_credentials（当前进程发
现操作远程lsass.exe进程内存
可疑行为）
memory_load_pe（当前进程发
现内存加载PE可疑行为）
network_from_shellcode（当前
进程调用网络API调用堆栈里


存在Shellcode地址）
remote_allocate_executed（当前
进程对其他远程进程进行申请
可执行内存的可疑行为）
dotnet_load（当前进程发生内
存加载.NET程序集可疑行为）
direct_systemcall（检测当前进
程发生直接调用syscall 或
sysenter绕过ntdll 使用 NT函
数(仅支持Win7 及以上 x64 系
统)）
parent_process_spoofing（当前
进程发生创建父进程欺骗的子
进程）
block_non_microsoft_binaries
（当前进程发生创建子进程，
并限定该子进程只能加载有
MicroSoft签名的 DLL 模块
type string 日志类型 "memory_shield"

#### 4.8.19 进程注入（process_injection）

日志格式示例:

```json
{"process_id":"4020","gid":"4bba20cf90009da1","process_sha1":"85ddffbef5ec5e52072c77abc363877e8bbf730a","process_parent_internal_name":null,"process_parent_path":"C:\\Program Files\\Listary\\ListaryService.exe","event_date_creation":1627525767526,"mid":"6a2a268e5ab930951706296ab4f422365f78f7bb0da1875a8c5cfd7e23e9993c","process_parent_original_name":null,"process_user":"PC-WIN-7\\Administrator","asset_id":"100103","type":"process_injection","target_process_guid":"e058f83d5776fa17e86fb64a5ecf6e41","uuid":"06C48BB2-7457-41E1-8157-FD49E7FCA00E","client_id":"8834179-3ef2a72f8ac8cfea4d41ed6c5629645a","mac":"00-50-56-8A-43-FB","asset_oid":"2643739354052240311","event_type":"Process_Injection","process_guid":"93f25a34cad5b7deeddc0dc3346e36c0","process_name":"ListaryHookHelper64.exe","process_original_name":null,"target_process_md5":"ac4c51eb24aa95b77f705ab159189e24","process_sign":"Bopsoft (Zaozhuang) Sales Department","timestamp":1627525768470,"computer_name":"PC-win-7","report_ip":"10.41.4.13","group_name":"gy","ip":"192.168.129.0","process_command_line":"\"C:\\ProgramFiles\\Listary\\ListaryHookHelper64.exe\"","process_parent_sign":"Bopsoft (Zaozhuang) Sales Department","injected_dll":"C:\\Program Files\\Listary\\ListaryHook64.dll","target_process_path":"C:\\Windows\\explorer.exe","process_internal_name":null,"target_process_sign":"Microsoft Windows","process_md5":"16818999e6cd151ea5d6e432be32af45","process_path":"C:\\Program Files\\Listary\\ListaryHookHelper64.exe","custom_group_paths":null,"process_parent_name":"ListaryService.exe","target_process_id":"3564","process_parent_command_line":"\"C:\\ProgramFiles\\Listary\\ListaryService.exe\""}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| gid | string | 终端分组 ID | "4bba20cf90009da1" |
| group_name | string | 终端分组 | "gy" |
| mid | string | 终端唯一标志 | "6a2a268e5ab930951706296ab4f422365f78f7bb0da1875a8c5cfd7e23e9993c" |
| mac | string | MAC 地址 | "00-50-56-8A-43-FB" |
| computer_name | string | 计算机名称 | "PC-win-7" |
| custom_group_paths | string | 终端自定义分组 | null |
| report_ip | string | 终端本地 IPV4地址 | "10.41.4.13" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| timestamp | long | 日志上报时间 | 1627525768470 |
| asset_oid | string | 资产组织id | "2643739354052240311" |
| asset_id | string | 资产id | "100103" |
| client_id | string | 终端设备标识 | "8834179- 3ef2a72f8ac8cfea4d41ed6c5629645a" |
| process_guid | string | 进程GUID | "93f25a34cad5b7deeddc0dc3346e36c0" |
| process_name | string | 进程名称 | "ListaryHookHelper64.exe" |
| process_id | string | 进程PID | "4020" |
| process_internal_name | string | 内部名称 | null |
| process_path | string | 进程路径 | "C:\ProgramFiles\Listary\ListaryHookHelper64.exe" |
| process_md5 | string | 进程MD5 | "16818999e6cd151ea 5d6e432be32af45" |
| process_sha1 | string | 进程SHA1 | "85ddffbef5ec5e52072c77abc363877e8bbf730a" |
| process__command_line | string | 进程命令行 | "\"C:\\ProgramFiles\\Listary\\ListaryHookHelper64.exe\"" |
| event_date_creation | long | 事件创建时间 | 1627525767526 |
| process_user | string | 进程用户名称 | "PC-WIN- 7\Administrator" |
| process_original_name | string | 进程原始文件名 | null |
| process_parent_name | string | 父进程名称 | "ListaryService.exe" |
| process_parent_path | string | 父进程全路径 | "C:\ProgramFiles\Listary\ListaryService.exe" |
| process_parent_command_line | string | 父进程命令行 | "\"C:\\ProgramFiles\\Listary\\ListaryService.exe\"" |
| process_parent_sign | string | 父进程文件签名 | "Bopsoft (Zaozhuang) Sales Department" |
| process_paren | string | 父进程内部名称 | null |
| process_parent_original_name | string | 父进程原始文件名 | null |
| process_sign | string | 进程文件签名 | "Bopsoft (Zaozhuang) Sales Department" |
| target_process_guid | string | 被注入进程GUID | "e058f83d5776fa17e86fb64a5ecf6e41" |
| target_process_id | string | 被注入进程PID | "3564" |
| target_process_md5 | string | 被注入进程MD5 | "ac4c51eb24aa95b77f 705ab159189e24" |
| target_process_path | string | 被注入进程路径 | "C:\Windows\explorer .exe" |
| injected_dll | string | 被注入DLL | "C:\ProgramFiles\Listary\ListaryHook64.dll" |
| target_process_sign | string | 被注入进程文件签名 | "Microsoft Windows" |
| event_type | string | 操作类型 | "Process_Injection" |


### 4.9 EDR 威胁告警（edr_alert）

日志格式示例：

```json
{"type":"edr_alert","alert_id":2788957435086241906,"gid":"4d67b9be1e0000c0","group_name":"edr","mid":"916fb9cf5509058e723735a7414af82d274bcf72c4c839e0644d8e86aa292a1b","mac":"00-0C-29-BC-5C-73","computer_name":"DESKTOP-G1JPE9R","custom_group_paths":",2788715602640896192,4d67b9be1e0000c0","report_ip":"192.168.149.189","ip":"10.43.84.110","client_id":"5140676-a4e38981588fd663277bc9acecf2d0ba","asset_oid":2715651939760080161,"asset_id":2743783992242209615,"client_login_user":"","severity":4,"category_id":3,"description":"IP 日志检测 dip","technique":"","tactic":"","create_time":1662348172000,"status":0,"rule_id":"99.0.0003","process_details":[{"process_name":"curl.exe","process_id":"15828","process_md5":"bdebd2fc4927da00eea263af9cf8f7ed","process_path":"C:\\Windows\\system32\\curl.exe","process_sign":"Microsoft Windows","process_command_line":"curl 106.115.103.130 ","process_create_time":0,"process_terminate_time":0,"process_guid":"70512dd92328f8f330377892e63cfc4e","process_parent_guid":"","is_alert_trigger":true}],"ioc_alerts":[[{"matched_ioc":"106.115.103.130:80","malicious_family":"Generic Trojan","malicious_type":"远控木马","kill_chain":"general","alert_name":"普通远控木马活动事件","protocol":"TCP"}]]}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| type | string | 告警类型 | "edr_alert |
| alert_id | int64 | 告警 id | 274227323075143996 |
| gid | string | 终端分组 ID | "2727394272251774366" |
| group_name | string | 终端分组 | "afm" |
| mid | string | 终端唯一标志 | "f56abb803263bc57acfcc9a848cd2199d74eae3175e27bb7cdc0637737f87a4a" |
| mac | string | MAC 地址 | "00-50-56-80-CA-40" |
| computer_name | string | 计算机名称 | "DESKTOP- H29B78M" |
| custom_group_paths | string | 终端自定义分组 | "" |
| report_ip | string | 终端本地 IPV4地址 | "10.41.0.182" |
| ip | string | 终端通信 IPV4地址 | "192.168.129.0" |
| client_id | string | 终端设备标识 | "6658956- 51fe26851e5c0c04e56d9ae0da7751dd" |
| asset_oid | int64 | 资产组织id | 2643739354052240311 |
| asset_id | int64 | 资产id | 100103 |
| client_login_user | string | 使用人 | "" |
| severity | int32 | 风险等级 "2"：低 “3”：中 “4”：高 告警类型 "1"：勒索病毒 “2”：终端异常行为应 "3"：IOC 告警 “4”：异常域名请求 “5”：钓鱼邮件攻击 "6"：无文件攻击 “7”：mimikatz 攻击 "8"：hash_dump 攻击 “4”：高 告警类型 "1"：勒索病毒 “2”：终端异常行为应 "3"：IOC 告警 “4”：异常域名请求 “5”：钓鱼邮件攻击 "6"：无文件攻击 “7”：mimikatz 攻击 "8"：hash_dump 攻击 | 2 |


“4”：高
告警类型
"1"：勒索病毒
“2”：终端异常行为应
"3"：IOC 告警
“4”：异常域名请求
“5”：钓鱼邮件攻击
"6"：无文件攻击
“7”：mimikatz 攻击
"8"：hash_dump 攻击
category_id int64 699
“9”：持久化攻击
“10”：白进程恶意利用
"601"：系统信息采集
“602”：At.exe 命令执行
"603"：Cmd 命令执行
“604”：Cscript 命令执行
“605”：Mshta 命令执行
"606"：Powershell 命令执行


| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| description | string | 告警详情 | "伪装sethc 执行" |
| technique | string | 技术点 | "" |
| tactic | string | 战术点 | "" |
| create_time | int64 | 发现时间 | 1630203683000 |
| status | int32 | 状态 "0"：新消息 - 命中规则产生告警的初始状态 | 0 |
| rule_id | string | 规则 id | "1.1.0006" |
| process_name | string | 进程名称 | "net1.exe" |
| process_id | string | 进程PID | "1764" |
| process_md5 | string | 进程MD5 | "40791d6fda39fa15ac 70e9fc9153adbb" |
| process_path | string | 进程路径 | "C:\WINDOWS\system32\net1.exe" |
| process_sign | string | 进程签名 | "Microsoft WindowsComponent Publisher" |
| process_command_line | string | 执行命令 | "net1 start WZCSVC" |
| process_create_time | int64 | 进程创建时间 | 1617218546211 |
| process_terminate_time | int64 | 进程退出时间 | 1627873001312 |
| process_guid | string | 进程 guid | “214b7574d55eb4adee3c9625d4fd429d” |
| process_parent_guid | string | 进程父 guid | “214b7574d55eb4adee3c9625d4fd429d” |
| matched_ioc | string | 匹配到的 IOC 告警 | "HLNh92h7CODHgfxReoEU1w==" |
| malicious_family | string | 家族信息 | "Generic Trojan" |
| malicious_type | string | 恶意类型 | "远控木马" |
| kill_chain | string | Kill Chain 阶段 | "c2" |
| alert_name | string | 告警名称 | "" |
| protocol | string | 协议 | "DNS" |
| client_id | string | 攻击终端 id | "" |
| computer_name | string | 攻击计算机名 | "" |
| group_name | string | 攻击终端分组 | "未资产绑定" |
| ip | string | 攻击终端 IP 地址 | "192.168.91.1" |
| mac | string | 攻击终端MAC 地址 | "08:00:20:0A:8C:6D" |
| login_user | string | 攻击终端使用人 | "" |
| disposal_advice | string | 攻击终端处置建议 | "对终端进行断网操作，以避免影响其他终端" |


### 4.10 终端审计


#### 4.10.1 文件审计(file_audit)

日志格式示例：

```json
{"client_domain":null,"client_info":null,"group_info":null,"operation_type":0,"client_core_number":null,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"remote_file_path":"F:\\WIN10手动连接QAX-STAFF.PDF","group_node_type":null,"client_os_bit":null,"asset_id":"2734471770584122427","client_type":null,"last_client":"A022096-NC","client_id":"9874449-a515fc548c7459e4810a6be4110be820","transfer_method":"copyout","asset_oid":"2715651939760080161","client_tos_dist":null,"user_info":null,"process_name":"Explorer.EXE","client_login_account":null,"client_tos_os":null,"download_url":null,"client_ip":null,"group_node_path":null,"user_source_factor_id":null,"client_os_version_main":null,"user_email":null,"create_time":1641974496,"path_level10":null,"client_os_version_describe":null,"client_os_version_build_version":null,"user_create_time":null,"group_oid":null,"user_user_name":null,"group_node_id":null,"transfer_channel":6,"client_tos_version":null,"login_user":null,"report_time":1641974500,"user_id":null,"user_real_name":null,"file_id":"4A36E1A6BAAE4F4A832B042B940BD335","upload_url":null,"collect_time":1642584784363,"group_tree_id":null,"last_client_id":"1303217-fae0265657d620120548793eea8b438e","user_name":null,"local_file_path":"C:\\Users\\ZHANGP~1\\AppData\\Local\\Temp\\tmpEDDE.tmp","user_state":null,"event_detail":null,"user_third_id":null,"client_report_ip":null,"client_nic_list":null,"last_user":null,"remote_account":null,"client_os":null,"user_source_factor_name":null,"client_name":null,"user_update_time":null,"local_file_is_exists":0,"auth_node_id":null,"client_mac":null,"download_fileid":null,"client_tos_arch":null,"user_group_info":null,"file_name":"C:\\Users\\ZHANGP~1\\AppData\\Local\\Temp\\tmpEDDE.tmp","path_level1":null,"path_level2":null,"path_level3":null,"path_level4":null,"path_level5":null,"path_level6":null,"path_level7":null,"file_size":446235,"path_level8":null,"path_level9":null,"search_id":null,"client_os_version_release_id":null,"group_node_name":null,"user_group_names":null,"user_group_id":null,"syslog_topic":"file_audit","audit_type":2}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 资产组织 ID | 2715651939760080161 |
| asset_id | int64 | 资产 ID | 2734471770584122427 |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | int64 | 事件的发生时间（unix 秒级时间戳） | 1627271668 |
| report_time | int64 | 事件的上报时间（unix 秒级时间戳） | 1627271668 |
| audit_type | int | 文件审计类型 1：文件操作 2：文件流转 | 2 |
| transfer_channel | int | 流转通道 1：HTTP 2：HTTPS 3：SMTP 4：FTP 5：OUTLOOK 6：移动存储 7：共享目录 | 1 |
| file_name | string | 被操作或流转的文件名称或者文件路径 | C:\Users\win10\Desktop\1\新建文件 |
| file_id | string | 通过文件水印写入的文件的唯一标识 | 9EEAA177EA914653A238ABEAB69EAD C5 |
| file_size | Int64 | 被操作或流转的文件大小，单位byte | 1234567 |
| event_detail | string | 文件审计的详细描述，根据终端的版本不同，这个字段可能为空 | chrome.exe进程将本地硬盘上的 QCMFileMonHK64_explorer.exe_1264.log 发送到jira.qianxin- inc.cn/rest/internal/2/ AttachTemporaryFile 。 |
| process_name | string | 文件操作或流转时涉及的进程 | chrome.exe |
| last_client | string | 当前文件中记录的文件水印信息中的上一个操作过文件的终 | A022096-NC |
| last_client_id | string | 当前文件中记录的文件水印信息中的上一个操作过文件的终端 ID | |
| last_user | string | 当前文件中记录的文件水印信息中的上一个操作过文件的用户 | |
| download_fileid | string | S3文件 ID | 2715651939760080161_2734471770584122427_2754796045824201539 |
| transfer_method | string | 流转方式 download_to_local：下载到本地: upload_to_site：上传到站点; receive：接收文件 send：发送文件; copyin：拷入; copyout：拷出 | |
| syslog_topic | string | 日志类型 | file_audit |


#### 4.10.2 IM 审计(im_audit)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2734471770584122427"},"id":"skylar_console_id"},"id":"edge-1634810069"},"mid":"7b648a5a2f717c9ebfc6acce0407f455d0b267810e614fb7ba85c14bc4210a71","client_type":"win","core_number":2,"mac":"00-50-56-A6-32-22","update_time":"2022-01-19T08:00:44Z","ie_version":"11.0.16299.371","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows 10 Enterprise","arch":1,"version":{"kernel_version":"10.0.16299","version":"1709"}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-CN","report_ip":"10.41.4.136","os":0,"create_time":"2022-01-18T07:34:38Z","ip":"192.168.129.0","os_version":{"release_id":"1709","build_version":"10.0.16299","main":"Windows 10","describe":"Enterprise"},"sys_space":"28499","login_account":"Administrator","memory_size":3071,"domain":"","name":"DESKTOP-8V2KA34","nic_list":[],"activation":false},"group_info":[{"node_type":0,"tree_id":"4c6dcac436009be1","node_name":"lupq","oid":"2734471770584122427","node_id":"2753640431790103521"}],"client_activation":"0","client_core_number":2,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":0,"asset_id":"2734471770584122427","client_type":"win","local_account":"用户b","client_id":"8280251-6c15eed7400806d4c29823a97f93e06e","asset_oid":"2715651939760080161","local_nickname":"nickname","client_tos_dist":"Windows 10 Enterprise","user_info":null,"client_state":0,"process_name":"进程名称","client_login_account":"Administrator","client_tos_os":1,"download_url":null,"action":1,"client_create_time":"2022-01-18T07:34:38Z","client_ip":"192.168.129.0","software_name":4,"group_node_path":"[\"全网计算机\",\"lupq\"]","user_source_factor_id":null,"client_os_version_main":"Windows 10","user_email":null,"create_time":1642585752,"path_level10":"","client_os_version_describe":"Enterprise","client_os_version_build_version":"10.0.16299","user_create_time":null,"group_oid":"2734471770584122427","message_type":2,"user_user_name":null,"client_memory_size":3071,"group_node_id":"4c6ea4cd2c008cf5","client_ie_version":"11.0.16299.371","client_tos_version":"1709","login_user":null,"report_time":1642585752,"user_id":null,"user_real_name":null,"client_sys_space":"28499","collect_time":1642585796248,"group_tree_id":"4c6dcac436009be1","last_client_id":null,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","chat_message":"b给a打招呼","user_state":null,"event_detail":"详细信息","user_third_id":null,"client_report_ip":"10.41.4.136","client_nic_list":"[]","remote_account":"用户a","client_os":0,"user_source_factor_name":null,"client_name":"DESKTOP-8V2KA34","user_update_time":null,"auth_node_id":"2753640431790103521,4c6ea4cd2c008cf5","client_mac":"00-50-56-A6-32-22","download_fileid":null,"client_tos_arch":1,"user_group_info":null,"path_level1":"全网计算机","path_level2":"lupq","path_level3":"lupq","path_level4":"lupq(本级)","path_level5":"","path_level6":"","client_system_language":"zh-CN","path_level7":"","client_update_time":"2022-01-19T08:00:44Z","file_size":1234567,"path_level8":"","client_mid":"7b648a5a2f717c9ebfc6acce0407f455d0b267810e614fb7ba85c14bc4210a71","path_level9":"","search_id":"2715651939760080161_2734471770584122427_4c6dcac436009be1_2753640431790103521_4c6ea4cd2c008cf5","client_os_version_release_id":"1709","group_node_name":"lupq","user_group_names":null,"remote_nickname":"nickname","user_group_id":null,"syslog_topic":"im_audit"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | Int64 | 事件的发生时间 | 1627271668 |
| report_time | Int64 | 事件的上报时间 | 1627271668 |
| software_name | int | 软件名称 1：QQ 2：微信 3：企业微信 4：钉钉 | |
| process_name | string | IM 的进程名 | QQ.exe |
| event_detail | string | IM 审计的详细描述，根据终端的版本不同，这个字段可能为空 | 本地用户：夏末的晨曦(601640460)通过 QQ发送文件： history.txt 给终端用户：K.O(65986008) |
| local_account | string | 聊天记录中的本地用户账号 | |
| remote_account | string | 聊天记录中的远程用户账号 | |
| local_nickname | string | 聊天记录中的本地用户昵称 | |
| remote_nickname | string | 聊天记录中的远程用户昵称 | |
| chat_message | string | 一条具体的聊天记录（如果是文件，就填写文件名） | |
| action | int | 1：发送 2：接收 | |
| message_type | int | 消息类型 1：文字 2：文件 | |
| download_fileid | string | S3文件 ID | 2715651939760080161_2734471770584122427_2754796045824201539 |
| file_size | Int64 | im 审计到的文件的大小，单位 byte | |
| syslog_topic | string | 日志类型 | im_audit |


#### 4.10.3 打印审计(print_audit)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2734471770584122427"},"id":"skylar_console_id"},"id":"edge-1634810069"},"mid":"1c9577c8a90f8b87d176b1db32a2766b66e5de37e7868b52caedc972cd449fb2","client_type":"win","core_number":2,"mac":"00-0C-29-07-83-C0","update_time":"2022-01-18T05:08:54Z","ie_version":"11.0.9600.18763","computer_working_group":"WorkGroup","tos":{"desktop":true,"os":1,"dist":"Windows 7 SP1 Ultimate","arch":1,"version":{"kernel_version":"6.1.7601","version":""}},"os_bit":0,"report_ipv6":"","state":0,"system_language":"zh-CN","report_ip":"192.168.245.131","os":0,"create_time":"2022-01-18T05:08:54Z","ip":"192.168.129.0","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows 7 SP1","describe":"Ultimate"},"sys_space":"47897","login_account":"Administrator","memory_size":3071,"domain":"","name":"RLLK1TH52CI60JP","nic_list":[],"activation":true},"group_info":[{"node_type":0,"tree_id":"4c6dcac436009be1","node_name":"全网计算机","oid":"2734471770584122427","node_id":"root"}],"client_activation":"1","client_core_number":2,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":0,"asset_id":"2734471770584122427","client_type":"win","client_id":"5853396-a72fae5c0a67748f56e9d03ae563f18b","asset_oid":"2715651939760080161","client_tos_dist":"Windows 7 SP1 Ultimate","user_info":null,"client_state":0,"process_name":"进程名称","client_login_account":"Administrator","client_tos_os":1,"download_url":null,"client_create_time":"2022-01-18T05:08:54Z","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\"]","user_source_factor_id":null,"client_os_version_main":"Windows 7 SP1","user_email":null,"copy_number":1,"create_time":1642586183,"path_level10":"","client_os_version_describe":"Ultimate","client_os_version_build_version":"6.1.7601","user_create_time":null,"group_oid":"2734471770584122427","user_user_name":null,"client_memory_size":3071,"group_node_id":"2753640431790103521","client_ie_version":"11.0.9600.18763","client_tos_version":"","login_user":null,"report_time":1642586183,"user_id":null,"user_real_name":null,"client_sys_space":"47897","collect_time":1642586597465,"group_tree_id":"4c6dcac436009be1","last_client_id":null,"client_report_ipv6":"","client_computer_working_group":"WorkGroup","user_state":null,"printer_type":"本地打印机","event_detail":null,"user_third_id":null,"client_report_ip":"192.168.245.131","client_nic_list":"[]","client_os":0,"user_source_factor_name":null,"client_name":"RLLK1TH52CI60JP","user_update_time":null,"print_title":"打印标题","auth_node_id":"2753640431790103521","client_mac":"00-0C-29-07-83-C0","download_fileid":"2715651939760080161_2744776541467575377_2744790849798852805","client_tos_arch":1,"user_group_info":null,"path_level1":"全网计算机","path_level2":"全网计算机","path_level3":"全网计算机(本级)","path_level4":"","path_level5":"","path_level6":"","client_system_language":"zh-CN","path_level7":"","client_update_time":"2022-01-18T05:08:54Z","path_level8":"","file_size":1234567,"client_mid":"1c9577c8a90f8b87d176b1db32a2766b66e5de37e7868b52caedc972cd449fb2","paper_type":"A4","path_level9":"","search_id":"2715651939760080161_2734471770584122427_4c6dcac436009be1_2753640431790103521","page_number":1,"client_os_version_release_id":"","group_node_name":"全网计算机","user_group_names":null,"printer_name":"Foxit Reader PDF Printer","user_group_id":null,"syslog_topic":"print_audit"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | Int64 | 事件的发生时间 | 1627271668 |
| report_time | Int64 | 事件的上报时间 | 1627271668 |
| process_name | string | 打印软件的进程名 | notepad.exe |
| event_detail | string | 打印审计的详细描述，根据终端的版本不同，这个字段可能为空 | 2022-01-12 16:07:13通过本地打印机 Microsoft Print toPDF打印了 1份3页 A4类型标题为： c:\users\zhangpiao02\ desktop\history.txt |
| print_title | string | 打印文件的路径 | c:\users\zhangpiao02\ desktop\history.txt |
| printer_type | string | 打印的类型 | 网络打印机 |
| printer_name | string | 打印机的名称 | Microsoft Print toPDF |
| page_number | int64 | 当前打印任务的页数 | |
| copy_number | int64 | 当前打印任务的份数 | |
| paper_type | string | 打印使用的纸张类型 | A4 |
| download_fileid | string | S3文件 ID | 2715651939760080161_2734471770584122427_2754796045824201539 |
| file_size | Int64 | 打印文件大小，单位 byte | |
| syslog_topic | string | 日志类型 | print_audit |


#### 4.10.4 邮件审计(mail_audit)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2734471770584122427"},"id":"skylar_console_id"},"id":"edge-1634810069"},"mid":"d1bf0fd74cbf11e67047267b32cb477b19f824ae9cb1e710e663be40f4bcd8a9","client_type":"winser","core_number":4,"mac":"00-50-56-8E-60-01","update_time":"2022-03-09T04:14:01Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":false,"os":1,"dist":"Windows Server 2008 R2 SP1 ServerStandard","arch":2,"version":{"kernel_version":"6.1.7601","version":""}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-CN","report_ip":"10.41.4.12","os":1,"create_time":"2022-01-27T04:11:14Z","ip":"192.168.129.0","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows Server 2008 R2 SP1","describe":"ServerStandard"},"sys_space":"27081","login_account":"Administrator","memory_size":8191,"domain":"","name":"WIN-DPTT2TD5RAO","nic_list":[],"activation":true},"group_info":[{"node_type":0,"tree_id":"4c853eb9f6008c72","node_name":"adsfads","oid":"2734471770584122427","node_id":"2756941143701752946"},{"node_type":1,"tree_id":"4c853eb9f6008c72","node_name":"test1","oid":"2734471770584122427","node_id":"2756941143701752946"}],"client_activation":"1","client_core_number":4,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0;1","client_os_bit":1,"asset_id":"2734471770584122427","client_type":"winser","client_id":"4799801-7569a90e87edb98af352fae03f30b716","asset_oid":"2715651939760080161","client_tos_dist":"Windows Server 2008 R2 SP1 ServerStandard","message_body":"邮件正文","user_info":null,"client_state":0,"process_name":"outlook.exe","client_login_account":"Administrator","client_tos_os":1,"client_create_time":"2022-01-27T04:11:14Z","client_ip":"192.168.129.0","group_node_path":"[\"全网计算机\",\"adsfads\"];[\"全网计算机\",\"test1\"]","user_source_factor_id":null,"client_os_version_main":"Windows Server 2008 R2 SP1","user_email":null,"create_time":1647852891,"path_level10":"","client_os_version_describe":"ServerStandard","client_os_version_build_version":"6.1.7601","user_create_time":null,"group_oid":"2734471770584122427;2734471770584122427","user_user_name":null,"client_memory_size":8191,"group_node_id":"4c854519ac008c72","client_ie_version":"8.0.7601.17514","mail_title":"邮件主题","client_tos_version":"","login_user":null,"report_time":1647852891,"user_id":null,"user_real_name":null,"client_sys_space":"27081","collect_time":1647852886845,"group_tree_id":"4c853eb9f6008c72;4c853eb9f6008c72","last_client_id":null,"user_name":null,"client_report_ipv6":"","client_computer_working_group":"WORKGROUP","sender_urls":"123@qq.com","user_state":null,"event_detail":null,"user_third_id":null,"client_report_ip":"10.41.4.12","client_nic_list":"[]","client_os":1,"user_source_factor_name":null,"addressee_urls":"456@qq.com","send_copy":"chaosong@qq.com","client_name":"WIN-DPTT2TD5RAO","user_update_time":null,"auth_node_id":"2756941143701752946,4c854519ac008c72","client_mac":"00-50-56-8E-60-01","client_tos_arch":2,"enclosure_detail":"[{\"enclosure_name\":\"违规外联六期测试点.xmind\",\"file_size\":152959,\"download_fileid\":\"2715651939760080161_2761578927502656911_2761730800180318354\"}]","user_group_info":null,"path_level1":"全网计算机","path_level2":"adsfads","path_level3":"adsfads","path_level4":"adsfads(本级)","path_level5":"","path_level6":"","client_system_language":"zh-CN","path_level7":"","client_update_time":"2022-03-09T04:14:01Z","path_level8":"","client_mid":"d1bf0fd74cbf11e67047267b32cb477b19f824ae9cb1e710e663be40f4bcd8a9","path_level9":"","search_id":"2715651939760080161_2734471770584122427_4c853eb9f6008c72_2756941143701752946_4c854519ac008c72,2715651939760080161_2734471770584122427_4c853eb9f6008c72_2756941143701752946_4cb8cdfd86008feb","enclosure_name":"a.txt","client_os_version_release_id":"","group_node_name":"adsfads","user_group_names":null,"user_group_id":null,"syslog_topic":"mail_audit"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | Int64 | 事件的发生时间 | 1627271668 |
| report_time | Int64 | 事件的上报时间 | 1627271668 |
| process_name | string | 邮件软件的进程名 | outlook.exe |
| sender_urls | string | 发件地址 | 123@qq.com |
| addressee_urls | string | 收件地址(多个用逗号分隔) | 456@qq.com |
| mail_title | string | 邮件主题 | chaosong@qq.com |
| send_copy | string | 抄送地址 | |
| enclosure_na | string | 附件名称（多个用逗号分隔） | |
| message_body | string | 邮件正文 | |
| enclosure_detail | string | 附件详情的json 字符串 [{ "enclosure_name":"" //附件名称 "file_size":"" //文件大小 "download_fileid":"" //S3 id }] | [{\"enclosure_name\": \"\u8fdd\u89c4\u5916\ u8054\u516d\u671f\u 6d4b\u8bd5\u70b9.xmind\",\"file_size\":152959,\"download_fileid \":\"2715651939760080161_2761578927502656911_2761730800180318354\"}] |
| syslog_topic | string | 日志类型 | mail_audit |


#### 4.10.5 网站审计(website_audit)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2734471770584122427"},"id":"skylar_console_id"},"id":"edge-1634810069"},"mid":"d1bf0fd74cbf11e67047267b32cb477b19f824ae9cb1e710e663be40f4bcd8a9","client_type":"winser","core_number":4,"mac":"00-50-56-8E-60-01","update_time":"2022-03-09T04:14:01Z","ie_version":"8.0.7601.17514","computer_working_group":"WORKGROUP","tos":{"desktop":false,"os":1,"dist":"Windows Server 2008 R2 SP1 ServerStandard","arch":2,"version":{"kernel_version":"6.1.7601","version":""}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-CN","report_ip":"10.41.4.12","os":1,"create_time":"2022-01-27T04:11:14Z","ip":"192.168.129.0","os_version":{"release_id":"","build_version":"6.1.7601","main":"Windows Server 2008R2 SP1","describe":"ServerStandard"},"sys_space":"27081","login_account":"Administrator","memory_size":8191,"domain":"","name":"WIN-DPTT2TD5RAO","nic_list":[],"activation":true},"group_info":[{"node_type":0,"tree_id":"4c853eb9f6008c72","node_name":"adsfads","oid":"2734471770584122427","node_id":"2756941143701752946"},{"node_type":1,"tree_id":"4c853eb9f6008c72","node_name":"test1","oid":"2734471770584122427","node_id":"2756941143701752946"}],"client_activation":"1","client_core_number":4,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0;1","client_os_bit":1,"asset_id":"2734471770584122427","client_type":"winser","client_id":"4799801-7569a90e87edb98af352fae03f30b716","asset_oid":"2715651939760080161","client_tos_dist":"Windows Server 2008 R2 SP1 ServerStandard","user_info":null,"client_state":0,"process_name":"chrome.exe","client_login_account":"Administrator","client_tos_os":1,"client_create_time":"2022-01-27T04:11:14Z","client_ip":"192.168.129.0","website_title":"百度一下，你就知道","group_node_path":"[\"全网计算机\",\"adsfads\"];[\"全网计算机\",\"test1\"]","user_source_factor_id":null,"client_os_version_main":"Windows Server 2008 R2 SP1","user_email":null,"create_time":1647852963,"path_level10":"","client_os_version_describe":"ServerStandard","client_os_version_build_version":"6.1.7601","user_create_time":null,"group_oid":"2734471770584122427;2734471770584122427","user_user_name":null,"client_memory_size":8191,"group_node_id":"4c854519ac008c72","client_ie_version":"8.0.7601.17514","client_tos_version":"","login_user":null,"report_time":1647852963,"user_id":null,"user_real_name":null,"client_sys_space":"27081","collect_time":1647852957473,"group_tree_id":"4c853eb9f6008c72;4c853eb9f6008c72","last_client_id":null,"target_url":"https://www.baidu.com","client_report_ipv6":"","client_computer_working_group":"WORKGROUP","user_state":null,"event_detail":null,"user_third_id":null,"client_report_ip":"10.41.4.12","client_nic_list":"[]","client_os":1,"user_source_factor_name":null,"client_name":"WIN-DPTT2TD5RAO","user_update_time":null,"auth_node_id":"2756941143701752946,4c854519ac008c72","client_mac":"00-50-56-8E-60-01","client_tos_arch":2,"user_group_info":null,"path_level1":"全网计算机","path_level2":"adsfads","path_level3":"adsfads","path_level4":"adsfads(本级)","path_level5":"","path_level6":"","client_system_language":"zh-CN","path_level7":"","client_update_time":"2022-03-09T04:14:01Z","path_level8":"","client_mid":"d1bf0fd74cbf11e67047267b32cb477b19f824ae9cb1e710e663be40f4bcd8a9","path_level9":"","search_id":"2715651939760080161_2734471770584122427_4c853eb9f6008c72_2756941143701752946_4c854519ac008c72,2715651939760080161_2734471770584122427_4c853eb9f6008c72_2756941143701752946_4cb8cdfd86008feb","client_os_version_release_id":"","group_node_name":"adsfads","user_group_names":null,"user_group_id":null,"syslog_topic":"website_audit"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | Int64 | 事件的发生时间 | 1627271668 |
| report_time | Int64 | 事件的上报时间 | 1627271668 |
| process_name | string | 浏览器的进程名 | chrome.exe |
| website_title | string | 网站主题 | |
| target_url | string | 网站url | https://www.baidu.com |
| syslog_topic | string | 日志类型 | website_audit |


#### 4.10.6 系统账号审计(system_account_audit)

日志格式示例：

```json
{"client_domain":"ESG.360ES.CN","account_type":2,"client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2790427180545343771"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.77fh-kqia-3obd-jd1o"},"mid":"40e3761106d5339dcaab0d4f5d8413b6833d73d2148fd38c5a582852c04a45c3","client_type":"win","core_number":12,"mac":"98-EE-CB-A5-79-3A","update_time":"2023-03-13T03:22:04Z","ipv6":"0000:0000:0000:0000:0000:ffff:0a2b:51b6","ie_version":"11.0.17763.771","computer_working_group":"","tos":{"desktop":true,"os":1,"dist":"Windows 10Enterprise","arch":2,"version":{"kernel_version":"17763.1577","version":"1809"}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"10.43.81.182","create_time":"2023-03-13T02:56:35Z","os":0,"ip":"","os_version":{"release_id":"1809","build_version":"17763.1577","main":"Windows10","describe":"Enterprise"},"sys_space":"30706","login_account":"wangbaoyu","memory_size":16266,"domain":"ESG.360ES.CN","name":"A019029-NC03","nic_list":[],"activation":true},"group_info":[{"node_type":0,"tree_id":"4e17ed10dc00002c","node_name":"全网计算机","oid":"2790427180545343771","node_id":"4e17ed10dc00002c"}],"client_activation":"1","client_core_number":12,"user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":1,"asset_id":"2790427180545343771","client_type":"win","client_id":"4472971-0e57021c0923dfe0cdd0da98c2fe5edf","asset_oid":"2715651939760080161","client_tos_dist":"Windows 10Enterprise","user_info":null,"client_state":0,"client_login_account":"wangbaoyu","client_tos_os":1,"action":3,"client_create_time":"2023-03-13T02:56:35Z","client_ip":"0000:0000:0000:0000:0000:ffff:0a2b:51b6","group_node_path":"[\"全网计算机\"]","user_source_factor_id":null,"client_os_version_main":"Windows10","user_email":null,"create_time":1678689399,"path_level10":"","client_os_version_describe":"Enterprise","client_os_version_build_version":"17763.1577","user_create_time":null,"group_oid":"2790427180545343771","user_user_name":null,"client_memory_size":16266,"group_node_id":"2813613458799460396","client_ie_version":"11.0.17763.771","client_tos_version":"1809","login_user":null,"report_time":1678689399,"user_id":null,"user_real_name":null,"client_sys_space":"30706","collect_time":1678689417278,"group_tree_id":"4e17ed10dc00002c","last_client_id":null,"client_report_ipv6":"","client_computer_working_group":"","user_state":null,"event_detail":null,"user_third_id":null,"client_report_ip":"10.43.81.182","client_nic_list":"[]","account_name":"zhangsan","client_os":0,"user_source_factor_name":null,"client_name":"A019029-NC03","user_update_time":null,"auth_node_id":"2813613458799460396","client_mac":"98-EE-CB-A5-79-3A","client_tos_arch":2,"user_group_info":null,"path_level1":"全网计算机","path_level2":"全网计算机","path_level3":"全网计算机(本级)","path_level4":"","path_level5":"","path_level6":"","client_system_language":"zh-JT","path_level7":"","client_update_time":"2023-03-13T03:22:04Z","path_level8":"","client_mid":"40e3761106d5339dcaab0d4f5d8413b6833d73d2148fd38c5a582852c04a45c3","path_level9":"","search_id":"2715651939760080161_2790427180545343771_4e17ed10dc00002c_2813613458799460396","client_os_version_release_id":"1809","group_node_name":"全网计算机","user_group_names":null,"user_group_id":null,"syslog_topic":"system_account_audit"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| asset_oid | int64 | 终端所在组织 ID | |
| asset_id | int64 | 资产 ID | |
| client_id | string | 终端在组织内的唯一标志 | 6700677- fc1c5f7c25470ce8eb290736197d6990 |
| create_time | Int64 | 事件的发生时间 | 1627271668 |
| report_time | Int64 | 事件的上报时间 | 1627271668 |
| account_type | int | 账号类型 | 1 |
| account_name | string | 系统账号名称 | zhangsan |
| action | int | 操作枚举 1:登录 2：注销 3：锁屏 4：解锁 | 1 |
| syslog_topic | string | 日志类型 | system_account_audit |


### 4.11 弹窗防护


#### 4.11.1 弹窗防护日志(popwnd_popup_log)

日志格式示例：

```json
{"asset_id":"2767451403185029126","asset_oid":"2715651939760080161","auth_node_id":"2775993061287658136","class_name":"1","client_activation":"1","client_computer_working_group":"WORKGROUP","client_core_number":"2","client_create_time":"2022-06-08T03:34:16Z","client_domain":"","client_id":"5496499-e214c2866fc4dfe0685fd75c24bd0c7b","client_ie_version":"11.0.18362.1","client_info":"{\"access_point\":{\"deployment_id\":{\"asset_id\":{\"oid\":\"2715651939760080161\",\"id\":\"2767451403185029126\"},\"id\":\"skylar_console_id\"},\"id\":\"console.qax-ats-ca.2715651939760080161.l7ox-yldu-luyb-yfmb\"},\"mid\":\"b1be2a84e99c66f1f95d64e91296df0b538e351196f718701d153ce4805ec59a\",\"client_type\":\"win\",\"core_number\":2,\"mac\":\"00-50-56-81-D5-69\",\"update_time\":\"2022-06-08T03:34:17Z\",\"ie_version\":\"11.0.18362.1\",\"computer_working_group\":\"WORKGROUP\",\"tos\":{\"desktop\":true,\"os\":1,\"dist\":\"Windows 10 Education\",\"arch\":2,\"version\":{\"kernel_version\":\"10.0.18363\",\"version\":\"1909\"}},\"os_bit\":1,\"report_ipv6\":\"\",\"state\":0,\"system_language\":\"zh-CN\",\"report_ip\":\"10.41.0.211\",\"os\":0,\"create_time\":\"2022-06-08T03:34:16Z\",\"ip\":\"172.16.2.0\",\"os_version\":{\"release_id\":\"1909\",\"build_version\":\"10.0.18363\",\"main\":\"Windows 10\",\"describe\":\"Education\"},\"sys_space\":\"32449\",\"login_account\":\"test\",\"memory_size\":4095,\"domain\":\"\",\"name\":\"DESKTOP-B82QDP7\",\"nic_list\":[],\"activation\":true}","client_ip":"172.16.2.0","client_login_account":"test","client_mac":"00-50-56-81-D5-69","client_memory_size":"4095","client_mid":"b1be2a84e99c66f1f95d64e91296df0b538e351196f718701d153ce4805ec59a","client_name":"DESKTOP-B82QDP7","client_nic_list":"[]","client_os":"0","client_os_bit":"1","client_os_version_build_version":"10.0.18363","client_os_version_describe":"Education","client_os_version_main":"Windows 10","client_os_version_release_id":"1909","client_report_ip":"10.41.0.211","client_report_ipv6":"","client_state":"0","client_sys_space":"32449","client_system_language":"zh-CN","client_tos_arch":"2","client_tos_dist":"Windows 10 Education","client_tos_os":"1","client_tos_version":"1909","client_type":"win","client_update_time":"2022-06-08T03:34:17Z","collect_ip":"","collect_time":"2022-06-08 03:37:41","collect_time_date":"","collect_time_hour":"","create_time":1654659455,"dev_ip":"","dev_type":"","group_info":"[{\"node_type\":0,\"node_name\":\"全网计算机\",\"tree_id\":\"4d0c9df67a000298\",\"oid\":\"2767451403185029126\",\"node_id\":\"root\"}]","group_node_id":"2775993061287658136","group_node_name":"全网计算机","group_node_path":"[\"全网计算机\"]","group_node_type":"0","group_oid":"2767451403185029126","group_tree_id":"4d0c9df67a000298","height":"500","location":4,"log_type":"","net_dom":0,"path_level1":"全网计算机","path_level10":"","path_level2":"全网计算机","path_level3":"全网计算机(本级)","path_level4":"","path_level5":"","path_level6":"","path_level7":"","path_level8":"","path_level9":"","popup_time":1654659456,"process_name":"createwin.exe","ptype":0,"raw_msg":"","rule_name":"1","search_id":"2715651939760080161_2767451403185029126_4d0c9df67a000298_2775993061287658136","serial_num":"","soft_name":"1","title":"1","user_create_time":"","user_email":"","user_group_id":"","user_group_info":"","user_group_names":"","user_id":"","user_info":"","user_mobile_phone_country_code":"","user_mobile_phone_number":"","user_real_name":"","user_source_factor_id":"","user_source_factor_name":"","user_state":"","user_third_id":"","user_update_time":"","user_user_name":"","width":"500","report_time":"2022-06-08 11:37:41","syslog_topic":"popwnd_popup_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | |
| asset_id | int64 | 资产id | |
| asset_oid | int64 | 资产组织id | |
| title | string | 弹窗标题 | 头条信息TIPS |
| soft_name | string | 软件名称 | 万能压缩 |
| process_name | string | 进程名称 | timehelp.exe |
| class_name | string | 弹窗类名 | * |
| location | int | 弹窗位置枚举： //未知 Unknown = 0; | 1 |
| rule_name | string | 弹窗规则名称 | 万能压缩-头条信息 0792 |
| height | string | 弹窗高度 | 500 |
| width | string | 弹窗宽度 | 600 |
| ptype | int | 弹窗拦截枚举 0： 自动拦截，云规则+本地规则内，直接拦截的弹窗日志 1： 手动拦截，规则外，终端用户通过客户端主动获取弹窗的日志 2： 确认拦截，云规则中，需要用户确认后进行拦截的日志 3： 忽略弹窗，云规则中，需 | 0 |
| popup_time | int64 | 弹窗出现时间 | 1654659669 |
| syslog_topic | string | 日志类型 | popwnd_popup_log |


### 4.12 安全空间


#### 4.12.1 安全空间日志(secure_space_event_log)

日志格式示例：

```json
{"asset_id":"2767978077240725245","asset_oid":"2713458968096707716","auth_node_id":"2775993061287658136","class_name":"1","client_activation":"1","client_computer_working_group":"WORKGROUP","client_core_number":"2","client_create_time":"2022-06-08T03:34:16Z","client_domain":"","client_id":"5496499-e214c2866fc4dfe0685fd75c24bd0c7b","client_ie_version":"11.0.18362.1","client_info":"{\"access_point\":{\"deployment_id\":{\"asset_id\":{\"oid\":\"2715651939760080161\",\"id\":\"2767451403185029126\"},\"id\":\"skylar_console_id\"},\"id\":\"console.qax-ats-ca.2715651939760080161.l7ox-yldu-luyb-yfmb\"},\"mid\":\"b1be2a84e99c66f1f95d64e91296df0b538e351196f718701d153ce4805ec59a\",\"client_type\":\"win\",\"core_number\":2,\"mac\":\"00-50-56-81-D5-69\",\"update_time\":\"2022-06-08T03:34:17Z\",\"ie_version\":\"11.0.18362.1\",\"computer_working_group\":\"WORKGROUP\",\"tos\":{\"desktop\":true,\"os\":1,\"dist\":\"Windows 10 Education\",\"arch\":2,\"version\":{\"kernel_version\":\"10.0.18363\",\"version\":\"1909\"}},\"os_bit\":1,\"report_ipv6\":\"\",\"state\":0,\"system_language\":\"zh-CN\",\"report_ip\":\"10.41.0.211\",\"os\":0,\"create_time\":\"2022-06-08T03:34:16Z\",\"ip\":\"172.16.2.0\",\"os_version\":{\"release_id\":\"1909\",\"build_version\":\"10.0.18363\",\"main\":\"Windows 10\",\"describe\":\"Education\"},\"sys_space\":\"32449\",\"login_account\":\"test\",\"memory_size\":4095,\"domain\":\"\",\"name\":\"DESKTOP-B82QDP7\",\"nic_list\":[],\"activation\":true}","client_ip":"172.16.2.0","client_login_account":"test","client_mac":"00-50-56-81-D5-69","client_memory_size":"4095","client_mid":"b1be2a84e99c66f1f95d64e91296df0b538e351196f718701d153ce4805ec59a","client_name":"DESKTOP-B82QDP7","client_nic_list":"[]","client_os":"0","client_os_bit":"1","client_os_version_build_version":"10.0.18363","client_os_version_describe":"Education","client_os_version_main":"Windows 10","client_os_version_release_id":"1909","client_report_ip":"10.41.0.211","client_report_ipv6":"","client_state":"0","client_sys_space":"32449","client_system_language":"zh-CN","client_tos_arch":"2","client_tos_dist":"Windows 10 Education","client_tos_os":"1","client_tos_version":"1909","client_type":"win","client_update_time":"2022-06-08T03:34:17Z","collect_ip":"","collect_time":"2022-06-08 03:37:41","collect_time_date":"","collect_time_hour":"","create_time":1654659455,"dev_ip":"","dev_type":"","group_info":"[{\"node_type\":0,\"node_name\":\"全网计算机\",\"tree_id\":\"4d0c9df67a000298\",\"oid\":\"2767451403185029126\",\"node_id\":\"root\"}]","group_node_id":"2775993061287658136","group_node_name":"全网计算机","group_node_path":"[\"全网计算机\"]","group_node_type":"0","group_oid":"2767451403185029126","group_tree_id":"4d0c9df67a000298","details":"aa","event_classify":1,"event_type":1,"result":1,"log_type":"","net_dom":0,"path_level1":"全网计算机","path_level10":"","path_level2":"全网计算机","path_level3":"全网计算机(本级)","path_level4":"","path_level5":"","path_level6":"","path_level7":"","path_level8":"","path_level9":"","event_time":1654659456,"rank":1,"raw_msg":"","label":"aa","search_id":"2715651939760080161_2767451403185029126_4d0c9df67a000298_2775993061287658136","rank_name":"高","name":"aa 空间","user_create_time":"","user_email":"","user_group_id":"","user_group_info":"","user_group_names":"","user_id":"","user_info":"","user_mobile_phone_country_code":"","user_mobile_phone_number":"","user_real_name":"","user_source_factor_id":"","user_source_factor_name":"","user_state":"","user_third_id":"","user_update_time":"","user_user_name":"","width":"500","report_time":"2022-06-08 11:37:41","syslog_topic":"secure_space_event_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | |
| asset_id | int64 | 资产id | |
| asset_oid | int64 | 资产组织id | |
| name | string | 安全空间名称 | |
| rank | int | 空间等级 | |
| rank_name | string | 空间等级名称 | |
| label | string | 空间标签 | * |
| event_classify | int | 事件分类 1 空间管理 2 空间管控 | 1 |
| event_type | int | 事件类型 ： 1 初始化 2 注销 3 锁闭 4解锁 5 备份 6 恢复 7 清理 8 剪切板拦截 9 网络访问拦截 10 进程操作拦截 11 文件操作拦截 12 注销空间 13空间文件导出 14 文件打印 15 清空空间 16 剪切板解密外发 17 导入 | 1 |
| event_time | int64 | 事件时间 | |
| result | int | 结果 1 成功 2 失败 3 阻止 | 1 |
| details | string | 详情 | |
| syslog_topic | string | 日志类型 | secure_space_event_log |


### 4.13 安全评估


#### 4.13.1 安全评估日志(sec_assess_result)

日志格式示例：

```json
{"client_domain":"","client_info":{"access_point":{"deployment_id":{"asset_id":{"oid":"2715651939760080161","id":"2824487531137991243"},"id":"skylar_console_id"},"id":"console.qax-ats-ca.2715651939760080161.04fr-yift-uwje-bzf7"},"mid":"6fd992032bfb5bb4944d9cc7032449dd7e272a9a1af552090e0829048aa17413","client_type":"win","core_number":8,"mac":"FA-16-3C-86-57-62","update_time":"2023-06-29T01:35:58Z","ipv6":"","ie_version":"11.0.14393.2007","computer_working_group":"WORKGROUP","tos":{"desktop":true,"os":1,"dist":"Windows Server 2016 ServerDatacenter","arch":2,"version":{"kernel_version":"14393.5921","version":"1607"}},"os_bit":1,"report_ipv6":"","state":0,"system_language":"zh-JT","report_ip":"10.48.58.58","create_time":"2023-06-28T09:40:38Z","os":0,"asset_version":{"update_time":"2023-06-28T10:34:38Z","peripheral_devices_version":"2023.06.05.2114","create_time":"2023-06-28T09:40:38Z","software_library_version":"2023.06.21.1138","virus_bd_version":"2023.05.21.1001","delete_at":"1970-01-01T00:00:00Z","virus_version":"2023.05.21.3001","patch_version":"2023.06.14.1000","main_program_version":"10.7.0.1000"},"ip":"10.48.58.58","os_version":{"release_id":"1607","build_version":"14393.5921","main":"Windows Server 2016","describe":"ServerDatacenter"},"asset_computer":{"update_time":"2023-06-28T09:40:43Z","create_time":"2023-06-28T09:40:43Z","board_serial_number":"976deaae-58ec-4f86-ac34-e48af963a25b","board_model":"","delete_at":"1970-01-01T00:00:00Z","board_bios":"SeaBIOS 1.11.0-2.el7 :04/01/2014","brand_model":"RDO OpenStack Compute(VirtualMachine)","board_chipset":"PCI to ISA Bridge","board_temperature":""},"sys_space":"201291","login_account":"tianqing","memory_size":16383,"domain":"","name":"DEV20V","nic_list":[],"activation":false,"online_info":{"last_time":"2023-06-29T02:22:15.006509700Z","is_online":true,"state":0}},"group_info":[{"node_type":0,"tree_id":"4e9794d46c003a3a","node_name":"全网终端","oid":"2824487531137991243","node_id":"4e9794d46c003a3a"}],"client_activation":"0","client_core_number":8,"user_mobile_phone_number":"","user_source_factor":"local","user_mobile_phone_country_code":0,"group_node_type":"0","client_os_bit":1,"asset_id":2824487531137991243,"client_type":"win","collect_time_date":"20230629","client_id":"4130848-ff8d975c6f0ca1c4d932f9e74a4dea60","asset_oid":2715651939760080161,"score":50,"client_tos_dist":"Windows Server 2016 ServerDatacenter","client_state":0,"user_info":{"third_id":"","update_time":"2023-06-29T02:21:17.526379Z","create_time":"2023-06-28T09:46:20.234285Z","user_name":"tianqing0","mobile_phone":{"country_code":0,"number":""},"source_factor_id":"","source_factor_name":"","real_name":"tianqing0","state":"ENABLE","source_factor":"local","email":""},"client_login_account":"tianqing","client_tos_os":1,"client_create_time":"2023-06-28T09:40:38Z","client_ip":"10.48.58.58","sectors_data":[{"state":true,"key":{"asset_id":{"oid":"2715651939760080161","id":"2824487531137991243"},"id":"2831579347398179386"}}],"group_node_path":"[\"全网终端\"]","user_source_factor_id":"","client_os_version_main":"Windows Server 2016","user_email":"","level":2,"path_level10":"","staff_info":{"third_id":"","update_time":"2023-06-29T02:21:17.526379Z","create_time":"2023-06-28T09:46:20.234285Z","user_name":"tianqing0","mobile_phone":{"country_code":0,"number":""},"source_factor_id":"","source_factor_name":"","real_name":"tianqing0","state":"ENABLE","source_factor":"local","email":""},"pass_num":0,"client_os_version_describe":"ServerDatacenter","client_os_version_build_version":"14393.5921","user_create_time":"2023-06-28T09:46:20.234285Z","client_memory_size":16383,"group_oid":"2824487531137991243","user_user_name":"tianqing0","raw_msg":null,"group_node_id":"2831579348253817402","client_ie_version":"11.0.14393.2007","client_tos_version":"1607","login_user":{"update_time":"2023-06-29T02:21:17Z","create_time":"2023-06-28T09:46:32Z","staff_id":{"asset_id":{"oid":"2715651939760080161","id":"2824487531137991243"},"id":"2831902759542864442"}},"user_id":"2831902759542864442","user_real_name":"tianqing0","client_sys_space":"201291","collect_time":1688005406452,"group_tree_id":"4e9794d46c003a3a","dev_type":null,"collect_time_hour":null,"unassess_num":0,"client_report_ipv6":"","created_at":1687946002,"client_computer_working_group":"WORKGROUP","user_state":"ENABLE","result":0,"log_type":null,"user_third_id":"","client_nic_list":"[]","client_report_ip":"10.48.58.58","client_os":0,"fail_num":1,"user_source_factor_name":"","client_name":"DEV20V","user_update_time":"2023-06-29T02:21:17.526379Z","auth_node_id":"2831579348253817402","client_mac":"FA-16-3C-86-57-62","client_tos_arch":2,"user_group_info":[{"meta":{"third_id":"","has_children":false,"create_time":"2023-06-26T04:13:31Z","third_parent_id":"","source":"INNER","leader_ids":[],"is_root":true,"update_time":"2023-06-26T04:13:31Z","parent_id":{"asset_id":{"oid":"2715651939760080161","id":"2824487531137991243"},"id":"0"},"name":"组织架构","creator_id":{"asset_id":{"oid":"2715651939760080161","id":"2824487531137991243"},"id":"0"},"ancestor_names":[""],"state":"ENABLE","ancestor_ids":[{"id":"0"}],"order":0,"desc":"组织架构根节点"},"version":"-6496162332246356447"}],"path_level1":"全网终端","path_level2":"全网终端","collect_ip":null,"path_level3":"全网终端(本级)","path_level4":"","path_level5":"","client_system_language":"zh-JT","path_level6":"","client_update_time":"2023-06-29T01:35:58Z","path_level7":"","serial_num":null,"client_mid":"6fd992032bfb5bb4944d9cc7032449dd7e272a9a1af552090e0829048aa17413","path_level8":"","path_level9":"","search_id":"2715651939760080161_2824487531137991243_4e9794d46c003a3a_2831579348253817402","client_os_version_release_id":"1607","group_node_name":"全网终端","user_group_names":"组织架构","net_dom":null,"dev_ip":null,"user_group_id":"2831579347398179386","syslog_topic":"sec_assess_result"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_id | string | 终端id | |
| asset_id | int64 | 资产id | |
| asset_oid | int64 | 资产组织id | |
| score | int64 | 评估分数 | |
| pass_num | int | 通过项数量 | |
| fail_num | int | 未通过项数量 | |
| unassess_num | int | 未评估项数量 | * |
| level | int | 安全等级 0安全 1低危 2中危 3高危 4 无 | 1 |
| created_at | int64 | 事件时间 | |
| syslog_topic | string | 日志类型 | sec_assess_result |


### 4.14 补丁管理


#### 4.14.1 补丁日志（patch_log）

日志格式示例：

```json
{"client_domain":null,"reason":0,"client_info":{"report_ip":"10.41.13.166","os":0,"create_time":"2021-04-02T08:40:08Z","ip":"10.41.13.166","os_version":{"release_id":"1511","build_version":"10.0.10586","main":"Windows 10","describe":"Professional"},"mid":"5649c48b06aa289a6c73037f0b92f86f5b0070a417cfc6416240c8b7e56620fe","sys_space":"42550","core_number":2,"login_account":"Administrator","mac":"00-50-56-B1-80-A8","memory_size":2047,"update_time":"2021-04-02T08:40:08Z","ie_version":"11.0.10586.20","computer_working_group":"WORKGROUP","domain":"","name":"DESKTOP-JHFNTIJ","os_bit":0,"nic_list":[],"report_ipv6":"","state":0,"activation":false,"system_language":"2052"},"group_info":{"node_type":0,"tree_id":"4b5054c25a0004c0","node_name":"","oid":"100103","node_id":"root"},"client_activation":"0","client_core_number":"2","user_mobile_phone_number":null,"user_source_factor":null,"user_mobile_phone_country_code":null,"group_node_type":"0","client_os_bit":"0","asset_id":100103,"exitcode":0,"patch_exist_num":"0","client_id":"3723951-762353d23e7c8b765c65026bfbe59661","operator":2,"patch_cloud_patch_status":"0","asset_oid":2643739354052240311,"kb_id":"3161102","event_type":1,"client_state":"0","user_info":null,"client_login_account":"Administrator","client_create_time":"2021-04-02T08:40:08Z","client_ip":"10.41.13.166","patch_patch_type":"0","group_node_path":"[]","user_source_factor_id":null,"client_os_version_main":"Windows 10","user_email":null,"create_time":1617353274,"patch_name":"2017 年 7 月 11 日，Office 2013 更新 （KB3172545）","patch_description":"提供有关 2017 年 7 月 11 日发布的 Office 2013 更新 （KB3172545） 的信息。","client_os_version_describe":"Professional","client_os_version_build_version":"10.0.10586","patch_cnurl":"http://support.microsoft.com/kb/3161102","user_create_time":null,"client_memory_size":"2047","group_oid":"100103","user_user_name":null,"group_node_id":"2713465372446557376","client_ie_version":"11.0.10586.20","patch_issues":null,"login_user":null,"user_id":null,"user_real_name":null,"client_sys_space":"42550","patch_os_type":"0","collect_time":1617353275205,"group_tree_id":"4b5054c25a0004c0","patch_info":{"cloud_patch_status":0,"cnurl":"http://support.microsoft.com/kb/3161102","patch_file_details":[{"file_status":false,"file_name":"windows10.0-kb3161102-x64_5d8bf62de2a4e651f8523d63589d0d2961bb2ad1.cab","file_size":"146631","architecture":"X64"},{"file_status":false,"file_name":"windows10.0-kb3161102-x86_3f063072582bd4aeef41ae19b05de562439c90eb.cab","file_size":"145851","architecture":"X86"},{"file_status":false,"file_name":"windows10.0-kb3161102-x64_0b5041dca0a5dcac76e681e3e86f0a264518888b.cab","file_size":"140199","architecture":"X64"},{"file_status":false,"file_name":"windows10.0-kb3161102-x86_ece5b9848dd46edfa823ca8e189f1298f36c4110.cab","file_size":"143957","architecture":"X86"},{"file_status":false,"file_name":"windows8.1-kb3161102-x64_bbe55dae6acd93c3061c9814ac43ae3be9e6aba3.cab","file_size":"142091","architecture":"X64"},{"file_status":false,"file_name":"windows8.1-kb3161102-x86_de654cd11c391ac1696bfb4a82233f1c54a10e14.cab","file_size":"141695","architecture":"X86"},{"file_status":false,"file_name":"windows6.1-kb3161102-x86_9d4153dfba18f5a3aeb81fdf172274ef5e53f013.cab","file_size":"159387","architecture":"X86"},{"file_status":false,"file_name":"windows6.1-kb3161102-x64_c56318ee4864593c7fb32efa7d63cd168d3d9b1a.cab","file_size":"159873","architecture":"X64"}],"level":2,"restart":true,"cveid":[""],"description":"","current_version":"","issues":"","all_num":"8","supersedes":["3170735"],"initial_version":"2021.01.05.1129","os_type":0,"name":"","cnnid":[""],"exist_num":"0","patch_type":0,"superseded":[],"publish_date":"1473757200"},"patch_cnnid":[""],"client_report_ipv6":null,"client_computer_working_group":"WORKGROUP","event_result":1,"patch_publish_date":"1473757200","user_state":null,"user_third_id":null,"client_nic_list":[],"client_report_ip":"10.41.13.166","client_os":"0","user_source_factor_name":null,"patch_all_num":"8","client_name":"DESKTOP-JHFNTIJ","user_update_time":null,"patch_current_version":null,"auth_node_id":"2713465372446557376","client_mac":"00-50-56-B1-80-A8","user_group_info":null,"path_level1":"","path_level2":"","patch_restart":"true","path_level3":null,"patch_initial_version":"2021.01.05.1129","patch_patch_file_details":null,"path_level4":null,"path_level5":null,"client_system_language":"2052","path_level6":null,"client_update_time":"2021-04-02T08:40:08Z","path_level7":null,"client_mid":"5649c48b06aa289a6c73037f0b92f86f5b0070a417cfc6416240c8b7e56620fe","patch_supersedes":["3170735"],"path_level8":null,"search_id":"2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376","path_level9":null,"patch_cveid":[""],"patch_level":"2","client_os_version_release_id":"1511","group_node_name":"CRH","user_group_names":null,"user_group_id":null,"patch_superseded":[],"syslog_topic":"patch_log"}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| patch_cnnid | string | 补丁对应的cnnvd漏洞 id | ”CNNVD-201901- 130_CNNVD- 201901- 124_CNNVD- 201901- 152_CNNVD- 201901- 151_CNNVD- 201901- 149_CNNVD- 201901- 179_CNNVD- 201901- 126_CNNVD- 201901- 137_CNNVD- 201901- |
| patch_all_numcloud_patch_statustatus | string | 该补丁的补丁文件总数 cloud_patch_s | "8" string 补丁在云端的状态 “0” 正常 “1” 被替换 “2” 已下架 ”0“ |
| patch_cnurl | string | 补丁官网介绍地址 | "http://support.microsoft.com/kb/3161102" |
| patch_current_version | string | 补丁库当前的版本 | ”2021.01.05.1129“ |
| patch_cveid | string | 对应的cve漏洞id | ”CVE-2019- 0575_CVE-2019- 0576_CVE-2019- 0579_CVE-2019- 0580_CVE-2019- 0581_CVE-2019- 0582_CVE-2019- 0577_CVE-2019- 0584_CVE-2019- 0538_CVE-2019- 0536_CVE-2019- 0543_CVE-2019- 0549_CVE-2019- 0554_CVE-2019- 0569_CVE-2019- 0570_CVE-2019- 0578_CVE-2019- 0583_ADV180012“ |
| patch_description | string | 补丁描述 | ”"现已确认有一个远程代码执行安全问题，攻击者可能会利用此问题从远程危及 Windows 系统的安全并获取对该系统的控制权。您可通过安装此 Microsoft 更新程序来保护计算机不受侵害。安装本更新 |
| patch_exist_num | string | 补丁对应的补丁文件的存在数量 | ”8“ |
| patch_initial_version | string | 这个补丁第一个发布的补丁库版本 | ”2020.01.05.1129“ |
| patch_issues | string | 补丁安装后可能出现的问题 | ”安装后需要重启“ |
| patch_name | string | 补丁名称 | ”Windows XP 安全更新程序 (KB902400)“ |
| patch_os_type | string | 这个补丁是用于哪种操作系统类型， ”1“ windows ”2“ Macintosh ”3“ Android | ”1“ |
| patch_patch_file_detailspatch_patch_typeype | string | 该补丁对应的补丁文件详情 patch_patch_t | null string 补丁类型， 可选值: ”0“ 'os'; ”1“ 'office'; ”2.“ other' ”0“ |
| patch_publish_date | string | 补丁发布日期 | ”1128612520“ |
| patch_restart | string | 补丁安装后是否需要重启 | ”true“ |
| patch_superseded | string | 这个补丁能够被哪些补丁取代 | ["3170733"] |
| patch_supersedes | string | 这个补丁能够取代哪些补丁 | ["3170735"] |
| patch_info | string | 补丁的文件详情 | "" |
| search_id | string | 资产oid、资产id、treeId、 nodeId，以下划线 _ 连接。 nodeId 就是当前终端分组的 id | "2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376" |
| patch_level | string | 补丁级别： ”0“ 安全更新， ”1“ 重要补丁， ”2“ 功能补丁 ”3“ 可选补丁 | "0" |
| event_type | int | 枚举值， 依次编号 从 0 开始 , 共 6 个占位 01 安装：策略、任务、 界面 2 卸载：任务、界面卸载补丁 3 智能忽略：多次安装失败智能忽略 4 发现：扫描到白名单上的未 | 1 |
| event_result | int | 枚举值， 依次编号 从 0 开始 , 共 3 个占位 01 成功 2 失败 3 发现补丁 | 1 |
| os_type | int | 操作系统 | 0 |
| level | int | 补丁级别 | 2 |
| reason | int | 原因 7 卸载失败 8 下载失败 9 管理员下发任务停止安装 10 用户忽略失败 11 用户取消忽略失败 12 该终端不需要安装此补丁 13 该补丁已在此终端被忽略 14 缺少依赖 syslog_topic string 日志类型 patch_log 7 卸载失败 8 下载失败 9 管理员下发任务停止安装 10 用户忽略失败 11 用户取消忽略失败 12 该终端不需要安装此补丁 13 该补丁已在此终端被忽略 14 缺少依赖 syslog_topic string 日志类型 patch_log | 0 |


7 卸载失败
8 下载失败
9 管理员下发任务停止安装
10 用户忽略失败
11 用户取消忽略失败
12 该终端不需要安装此补丁
13 该补丁已在此终端被忽略
14 缺少依赖
syslog_topic string 日志类型 patch_log
表2.4.1补丁日志（patch_log）



## 5 其他日志


### 5.1 终端概况


#### 5.1.1 终端概况(information_gathering_client_summary_result)

终端概况属于状态信息日志，实时变化，需全量转发，数据量比较大，，因此采用定时
任务方式外发到syslog 服务器，用户可按需设置日志发送频率，频率设置支持 1小
时、3小时、6小时、12小时、24小时；如果外发多个服务器，该频率设置需要一
致。设置入口：系统管理-系统设置-数据外发-syslog数据外发设置：
日志格式示例：

```json
{"client_domain":"edu.cn88","group_info":null,"client_info":null,"client_activation":"false","access_point_name":"管理中心","client_type":"winser","collect_time_date":null,"login_user_phone_number":"18955662233","client_os_dist":"Windows 10 Enterprise","user_info":null,"client_login_account":"testAdmin","client_os_version_number":"1709","client_ip":"1.0.0.56","patch_version":"2022.07.14.1000","create_time":1670566861389072354,"raw_msg":null,"login_user":null,"login_user_contact":null,"client_last_time":"2022-12-08T08:03:28Z","client_is_online":"false","collect_time":null,"dev_type":null,"collect_time_hour":null,"login_user_sectors":"组织架构","client_computer_working_group":"workinggroup","staff_real_name":"ljp","log_type":null,"client_report_ip":"1.0.0.56","client_os":"1","login_user_email":"ljp@qianxin.com","client_name":"Test-jay-55","main_program_version":"10.3.0.3100","brand_model":"LENOVO 10SWCTO1WW(ThinkCentre M720t-N000)","client_os_arch":"2","client_mac":"4f-b2-bc-f5-32-8a","login_user_user_name":"ljp","login_user_real_name":"ljp","user_group_info":null,"login_user_source_factor":"本地用户","collect_ip":null,"serial_number":"VMware-56 4d 4e ad 92 ad b7 3e-8915 82 cd ef b5 ba 01","client_system_language":"zh-CN","group_node_names":"全网计算机","serial_num":null,"net_dom":null,"login_user_employee_number":null,"virus_version":"2022.11.29.3001","dev_ip":null,"syslog_topic":"information_gathering_client_summary_result","login_user_station":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| client_name | string | 计算机名 | "Test-jay-55" |
| client_is_online | string | 在线状态 | "false" |
| group_node_names | string | 终端分组 | "全网计算机" |
| client_report_ip | string | 终端本地 IPV4地址 | "1.0.0.56" |
| client_ip | string | 终端通信 IPV4地址 | "1.0.0.56" |
| client_mac | string | MAC 地址 | "4f-b2-bc-f5-32-8a" |
| client_type | string | 客户端类型 | "winser" |
| client_os | string | 操作系统类型 “0”: UNKNOWN_OS "1": WINDOWS | "1" |
| client_os_dist | string | 操作系统版本 | "Windows 10Enterprise" |
| client_os_version_number | string | 操作系统版本号 | "1709" |
| client_os_arch | string | 系统架构 "0": "UNKNOWN_ARCH", "1": I386 "2": X86_64 "3": ARM "4": ARM64 "5": MIPS "6": MIPS64 "7": LOONGARCH32 "8": LOONGARCH64 | "2" |
| client_system_language | string | 系统语言 | "zh-CN" |
| client_activation | string | 操作系统激活状态 | "false" |
| client_domain | string | 域 | "edu.cn88" |
| client_login_account | string | 操作系统账号 | "testAdmin" |
| client_last_time | string | 最后在线时间 | "2022-12- 08T08:03:28Z" |
| client_computer_working_group | string | 工作组 | "workinggroup" |
| staff_real_name | string | 资产责任人 | "ljp" |
| login_user_real_name | string | 使用人 | "ljp" |
| login_user_user_name | string | 用户名 | "ljp" |
| login_user_sectors | string | 用户分组 | "组织架构" |
| login_user_phone_number | string | 手机号 | "18955662233" |
| login_user_email | string | 邮箱 | "ljp@qianxin.com" |
| login_user_source_factor | string | 用户来源 | "本地用户" |
| login_user_contact | string | 联系方式 | null |
| login_user_employee_number | string | 工号 | null |
| login_user_sta | string | 岗位 | null |
| access_point_name | string | 接入点 | "管理中心" |
| main_program_version | string | 主程序版本 | "10.3.0.3100" |
| serial_number | string | 序列号 | "VMware-56 4d 4e ad 92 ad b7 3e-89 15 82cd ef b5 ba 01" |
| brand_model | string | 计算机型号 | "LENOVO 10SWCTO1WW(ThinkCentre M720t- N000)" |
| virus_version | string | 病毒库版本 | "2022.11.29.3001" |
| patch_version | string | 补丁库版本 | "2022.07.14.1000" |
| syslog_topic | string | 日志类型 | information_gathering_client_summary_result |


表2.14.1终端概况

### 5.2 系统日志

天擎管理中心的系统日志转发，包含有管理员日志、系统运行日志、系统升级日
志。对应天擎管理中心页面：



#### 5.2.1 管理员日志(operation_audit_log)

日志格式示例：

```json
{"request":null,"create_time":1670827544,"asset_id":2795221464750489887,"source":"奇安信天擎终端安全管理系统","entity_id":null,"uuid":"607d65f6-3cb8-4066-80ac-5040b9ad8b17","operator":2802480805320851645,"asset_oid":2715229325145146394,"operator_name":"system001","path":"设置系统管理/系统设置/数据导出","client_ip":"172.16.0.1","op_type":106,"collect_time":1670827548276,"op_level":1,"status":3}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| op_type | int32 | 业务枚举值 | 106 |
| op_level | int32 | 操作等级 1：普通操作 0：高危操作 | 1 |
| operator | int64 | 操作管理员id | 2802480805320851645 |
| operator_name | string | 管理员的名字 | "system001" |
| path | string | 操作入口，由前端统一维护映射表，请求时通过header带上 | "\u8bbe\u7f6e\u7cfb\u 7edf\u7ba1\u7406/\u7cfb\u7edf\u8bbe\u7f6e /\u6570\u636e\u 5bfc\u51fa" |
| entity_id | string | 操作对象的id | null |
| status | int32 | 操作状态 1：新发起 2：失败 3：成功 | 3 |
| client_ip | string | 终端通信 IPV4地址 | "172.16.0.1" |


表2.15.1管理员日志

#### 5.2.2 系统运行日志(system_runtime_log)


| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| start_time | Int64 | 事件开始时间 | |
| end_time | Int64 | 事件结束时间 | |
| operate_type | string | 系统操作类型 | |
| event | string | 事件 | |
| message | string | 描述信息 | |
| details | string | 日志明细 | |
| source | string | 场景标记 | |
| payload | long | 渲染模板变量该参数的取值在 系统运行日志业务接入 中登记 | |
| start_time | Int64 | 事件开始时间 | |
| end_time | Int64 | 事件结束时间 | |


表2.15.2系统运行日志

#### 5.2.3 系统升级日志(system_upgrade_log)

日志格式示例：

```json
{"result":5,"asset_oid":2715229325145146394,"module_id":"skylar_edr_ioa","create_time":1670828273,"module":1,"asset_id":2795221464750489887,"source":4,"collect_time":1670828276308,"describe":0,"upgrade_type":4,"version":null,"source_url":null}
```

| 字段标记 | 类型 | 说明 | 输出示例 |
| --- | --- | --- | --- |
| source | int32 | 升级来源 1：互联网 2：上级管理系统 3：指定管理系统 4：本地升级 | 4 |
| source_url | string | 升级来源地址。仅在升级来源为上 | null |
| upgrade_type | int32 | 升级类型 1：检查更新 2：检查更新文件 3：安装升级文件 4：本地导入 5：下载更新文件 | 4 |
| module | int32 | 模块名: 1：中控台主程序 2：windows 终端主程序 3：windows server终端主程序 4：linux 终端主程序 5：mac 终端主程序 6：windows 病毒库 7：windows server病毒库 8：linux 病毒库 9：mac 病毒库 10：windows BD病毒库 11：windows server BD 病毒库 12：linux BD病毒库 13：mac BD病毒库 14：avira 病毒库 15：外设库 16：windows补丁库 20：windows server补丁库 17：软件库 27：windows server软件库 18：规则库 19：终端升级默认配置 21：windows扫描引擎 22：windows server扫描引擎 23：win7加固 24：xp加固 25：IOC 规则库 26：IOA规则库 28：windows客户端主程序 | 1 |
| result | int32 | 升级结果 3：成功 5：失败 | 5 |
| describe | int32 | 失败原因 0：其他原因 1：磁盘空间不足 2：文件校验失败 3：文件下载失败 4：取消下载 | 0 |
| version | string | 升级后版本号 | null |
| module_id | string | 模块名对应的id | "skylar_edr_ioa" |


表2.15.3系统升级日志
