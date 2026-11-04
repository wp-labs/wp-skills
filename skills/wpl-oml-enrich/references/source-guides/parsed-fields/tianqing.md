# WPL 解析字段汇总：`tianqing`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/tianqing/parse.wpl`
- 样本：`data/in_dat/tianqing/gen.dat`
- 样本 SHA-256：`ef19cdb17e1dd96a85aee3ffe0930dc4bb74b6e8067e4d70cbecad427525b021`（用于保证重复生成结果可复核）
- 输入：57 条；逐条解析成功：57；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `account_name` | `chars` | 45, 57 | YUNWEI$；XXXXXX | 是 |
| `account_user` | `chars` | 45, 57 | ；XXXXXX | 是 |
| `action` | `chars, digit` | 10, 15, 16, 30, 30, 31, 36 | 21；1；ccc | 是 |
| `activation` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | false；true | 是 |
| `admin_name` | `chars` | 20, 21, 25, 26 | admin | 是 |
| `alarm_category` | `digit` | 17, 29 | 1 | 否 |
| `alarm_type` | `digit` | 17, 19, 27, 29 | 1 | 否 |
| `alert_id` | `chars` | 1, 2, 3, 4, 5, 6, 22 | 2788957435086241906；2897526172445364727；2880734787297915419 | 是 |
| `alert_name` | `chars` | 1, 2, 3, 3, 4, 5, 6, 22, 22 | 普通远控木马活动事件；检测到远程RDP爆破；进程\"nslookup.exe\"访问了恶意域名:\"blaxaplayer.com\"。 | 是 |
| `alert_name/en_US` | `chars` | 2, 3, 4, 5, 6, 22 | Remote RDP brute force detected；Process\"nslookup.exe\" access malicious domain:\"blaxaplayer.com\".；Found that account \"NetUser\" changed password | 否 |
| `alert_name/zh_TW` | `chars` | 2, 3, 4, 5, 6, 22 | 偵測到遠程RDP爆破；進程\"nslookup.exe\"訪問了惡意域名:\"blaxaplayer.com\"。；發現帳戶\"NetUser\"修改密碼 | 否 |
| `asset_id` | `chars, digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57 | 2743783992242209615；2868257359929541780；2838024086184002130 | 是 |
| `asset_oid` | `chars, digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57 | 2715651939760080161；2653788242175861718；2643739354052240400 | 是 |
| `attack_cmd` | `chars` | 9, 24 | ；C:\\Program Files\\Common Files\\Microsoft Shared\\EQUATION\\EQNEDT32.EXE -Embedding | 否 |
| `attack_time` | `time` | 9, 24 | 2026-09-02T10:05:47.536497；2026-09-02T00:03:23 | 是 |
| `attack_type` | `chars` | 9, 24 | 2 | 是 |
| `audit_type` | `chars` | 55 | 2 | 是 |
| `auth_node_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2814380010620583951,4e33ecfae200000f；2713465372446557376,4b505991d600002904c00000；2829107104009173701,4e8609a858003ac5 | 是 |
| `batch_no` | `chars` | 22 | 98@5777308 | 否 |
| `behavior` | `chars` | 55 | 0 | 是 |
| `build_version` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 7601:Service Pack 1；6.1.7601；15063.483 | 是 |
| `capacity` | `chars` | 56 | 7161 | 是 |
| `category_id` | `chars` | 1, 2, 3, 4, 5, 6, 22 | 3；801；2 | 是 |
| `check_status` | `digit` | 13, 32 | 1 | 否 |
| `check_std/check_std/en-us` | `chars` | 14, 33 | Disabled | 否 |
| `check_std/check_std/zh-cn` | `chars` | 14, 33 | 已禁用 | 否 |
| `check_std/check_std/zh-tw` | `chars` | 14, 33 | ；zh-twsdd | 否 |
| `client_activation` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 0；1 | 是 |
| `client_computer_working_group` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | WORKGROUP；；client_computer_working_groupsdd | 是 |
| `client_core_number` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2；4；8 | 是 |
| `client_create_time` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2026-09-02T10:08:18Z；2026-09-02T08:50:34Z；2026-09-02T08:04:11Z | 是 |
| `client_create_time ` | `chars` | 31 | 2026-09-02T08:50:36Z | 否 |
| `client_domain` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；ESG.360ES.CN | 是 |
| `client_id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57 | 5140676-a4e38981588fd663277bc9acecf2d0ba；0881058-dfb9a23257c64098060e699601b17217；7036994-ffdc79ca939f96375c1605a3ba6d71ef | 是 |
| `client_ie_version` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 8.0.7601.17514；11.0.15063.0；11.0.9600.19597 | 是 |
| `client_info/access_point/deployment_id/asset_id/id` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 2811278348364284476；2824526863441854789；100231 | 否 |
| `client_info/access_point/deployment_id/asset_id/oid` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 2715651939760080161；2653788242175861718；2715543661537396001 | 否 |
| `client_info/access_point/deployment_id/id` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | skylar_console_id | 否 |
| `client_info/access_point/id` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | console.qax-ats-ca.2715651939760080161.rw55-wpl6-1mna-2jsl；console-0；center | 否 |
| `client_info/activation` | `bool` | 55, 56 | True | 否 |
| `client_info/asset_computer/board_bios` | `chars` | 13, 32, 55, 56 | SeaBIOS 1.11.0-2.el7:04/01/2014；HUAWEI 1.22 :12/18/2021；LENOVO M4ZKT43A :11/04/2024 | 否 |
| `client_info/asset_computer/board_chipset` | `chars` | 13, 32, 55, 56 | PCI to ISA Bridge；PCI standard ISA bridge；Intel(R) LPC Controller/eSPI Controller (B660) - 7A86 | 否 |
| `client_info/asset_computer/board_model` | `chars` | 13, 32, 55, 56 | ；sddboard_model；HUAWEI PUL-WDX9-PCB-B1 | 否 |
| `client_info/asset_computer/board_serial_number` | `chars` | 13, 32, 55, 56 | 58577bc3-bc84-44e9-9f0a-47feeb446873；YLYYU21602001810；YLX56BN5 | 否 |
| `client_info/asset_computer/board_temperature` | `chars` | 13, 32, 55, 56 | ；sddboard_temperature | 否 |
| `client_info/asset_computer/brand_model` | `chars` | 13, 32, 55, 56 | RDO OpenStack Compute(Virtual Machine)；HUAWEI PUL-WDX9(MateStation)；LENOVO 90VT00FGCD(TianYi510S-07IRB) | 否 |
| `client_info/asset_computer/create_time` | `chars` | 13, 32, 55, 56 | 2026-09-02T08:04:14Z；2026-09-02T08:51:36Z；2026-09-02T04:02:00Z | 否 |
| `client_info/asset_computer/delete_at` | `chars` | 13, 32, 55, 56 | 2026-09-02T00:00:00Z | 否 |
| `client_info/asset_computer/update_time` | `chars` | 13, 32, 55, 56 | 2026-09-02T08:04:14Z；2026-09-02T08:51:37Z；2026-09-02T00:10:47Z | 否 |
| `client_info/asset_version/create_time` | `chars` | 13, 32, 55, 56 | 2026-09-02T08:04:11Z；2026-09-02T08:51:34Z；2026-09-02T04:01:55Z | 否 |
| `client_info/asset_version/delete_at` | `chars` | 13, 32, 55, 56 | 2026-09-02T00:00:00Z | 否 |
| `client_info/asset_version/main_program_version` | `chars` | 13, 32, 55, 56 | 10.7.0.1000；10.7.0.2815 | 否 |
| `client_info/asset_version/patch_version` | `chars` | 13, 32, 55, 56 | 2023.02.15.1000；2026.05.13.1000 | 否 |
| `client_info/asset_version/peripheral_devices_version` | `chars` | 13, 32, 55, 56 | 2023.06.05.2114；2026.02.09.1906 | 否 |
| `client_info/asset_version/software_library_version` | `chars` | 13, 32, 55, 56 | 2023.06.09.1516；2026.05.12.0841 | 否 |
| `client_info/asset_version/update_time` | `chars` | 13, 32, 55, 56 | 2026-09-02T08:04:11Z；2026-09-02T08:51:35Z；2026-09-02T00:49:41Z | 否 |
| `client_info/asset_version/virus_bd_version` | `chars` | 13, 32, 55, 56 | 2023.05.21.1001；0.0.0.0 | 否 |
| `client_info/asset_version/virus_version` | `chars` | 13, 32, 55, 56 | 2023.05.21.3001；2026.05.17.3001 | 否 |
| `client_info/client_type` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | win | 否 |
| `client_info/computer_working_group` | `chars` | 55, 56 | WORKGROUP | 否 |
| `client_info/core_number` | `digit` | 55, 56 | 6；10 | 否 |
| `client_info/create_time` | `chars` | 20, 21, 25, 26, 55, 56 | 2026-09-02T10:08:18Z；2026-09-02T08:50:34Z；2026-09-02T04:01:55Z | 否 |
| `client_info/domain` | `chars` | 55, 56 |  | 否 |
| `client_info/ie_version` | `chars` | 55, 56 | 11.0.19041.1566；11.0.26100.1 | 否 |
| `client_info/ip` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 11.0.27.5 | 否 |
| `client_info/ipv6` | `chars` | 7, 13, 20, 21, 25, 26, 32, 38, 55, 56 | ；2004::2001；2004::2003 | 否 |
| `client_info/login_account` | `chars` | 55, 56 | LQQ；Lenovo | 否 |
| `client_info/mac` | `chars` | 55, 56 | 90-98-38-CC-62-87；D0-F4-05-3D-DE-B7 | 否 |
| `client_info/memory_size` | `digit` | 55, 56 | 16384 | 否 |
| `client_info/mid` | `chars` | 55, 56 | 95a443509a4d3a7eaca6d0492ec9b1a0889402e1cfe73d1b09f1113b47cf4859；fc34fec09c1aefcf7de90f2181d04305fc9f4120a8d1a187ea6e99730507e073 | 否 |
| `client_info/name` | `chars` | 55, 56 | DESKTOP-lqq；DESKTOP-R2UFGAO | 否 |
| `client_info/online_info/is_online` | `bool` | 13, 32, 55, 56 | True | 否 |
| `client_info/online_info/last_time` | `chars` | 13, 32, 55 | 2026-09-02T09:30:11.008757800Z；2026-09-02T08:51:38.000000000Z；2026-09-02T02:43:03.002463152Z | 否 |
| `client_info/online_info/state` | `digit` | 13, 32, 55, 56 | 0 | 否 |
| `client_info/os` | `digit` | 55, 56 | 0 | 否 |
| `client_info/os_bit` | `digit` | 55, 56 | 1 | 否 |
| `client_info/os_version/build_version` | `chars` | 55, 56 | 19043.2364；26100.1000 | 否 |
| `client_info/os_version/describe` | `chars` | 55, 56 | CoreCountrySpecific | 否 |
| `client_info/os_version/main` | `chars` | 55, 56 | Windows 10；Windows 11 | 否 |
| `client_info/os_version/release_id` | `chars` | 55, 56 | 21H1；24H2 | 否 |
| `client_info/report_ip` | `chars` | 55, 56 | 11.0.27.5 | 否 |
| `client_info/report_ipv6` | `chars` | 55, 56 |  | 否 |
| `client_info/state` | `digit` | 55, 56 | 0 | 否 |
| `client_info/sys_space` | `chars` | 55, 56 | 53772；252874 | 否 |
| `client_info/system_language` | `chars` | 55, 56 | zh-JT | 否 |
| `client_info/tos/arch` | `digit` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 1；2 | 否 |
| `client_info/tos/desktop` | `bool` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | True | 否 |
| `client_info/tos/dist` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | Windows 7 SP1 HomeBasic；Windows 10Enterprise；Windows 7 SP1 Enterprise | 否 |
| `client_info/tos/os` | `digit` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 1 | 否 |
| `client_info/tos/version/kernel_version` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 7601:Service Pack 1；15063.483；6.1.7601 | 否 |
| `client_info/tos/version/version` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 6.1；1703； | 否 |
| `client_info/update_time` | `chars` | 55, 56 | 2026-09-02T00:09:43Z；2026-09-02T23:36:50Z | 否 |
| `client_ip` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 55, 56, 57 | 11.0.27.5；192.168 .129 .0； | 是 |
| `client_login_account` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | zhangpeng15；Administrator；tianqing | 是 |
| `client_login_user` | `chars` | 1, 2, 3, 4, 5, 6, 22 | ；client_login_user | 是 |
| `client_mac` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 00-0C-29-65-F1-53；00-50-56-80-C8-49；FA-16-3C-61-27-C8 | 是 |
| `client_memory_size` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2047；6143；16383 | 是 |
| `client_mid` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 1909aacaa9d3411b9237145b0bada7ee；09d24a99dfe6f5d9bbf3e79865aa2d02a66158d59c1657d55a496cf15786df61；a9e9ad68245c374bc91c54faf756d2ec114c9a2030e8b80b984d177020b04cc8 | 是 |
| `client_name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | WIN-UMAG4B1GGKV；Test-shifang-Win7；QAX02V | 是 |
| `client_nic_list` | `chars` | 7, 13, 20, 21, 25, 26, 32, 38, 55, 56 | []；[\"enps-1\"] | 是 |
| `client_nic_list[0]` | `chars` | 24, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37 | enps-1；ensp11；eth1 | 否 |
| `client_os` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 0 | 是 |
| `client_os_bit` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 0；1 | 是 |
| `client_os_version_build_version` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 7601:Service Pack 1；6.1.7601；15063.483 | 是 |
| `client_os_version_describe` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | HomeBasic；Ultimate；Enterprise | 是 |
| `client_os_version_main` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | Windows 7 SP1；Windows 10；Windows 11 | 是 |
| `client_os_version_release_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 6.1；；1703 | 是 |
| `client_report_ip` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56, 57 | 11.0.27.5； | 是 |
| `client_report_ipv6` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；2003::2003 | 是 |
| `client_state` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 0 | 是 |
| `client_sys_space` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 45565；32061；31163 | 是 |
| `client_system_language` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | zh-JT；2052 | 是 |
| `client_tos_arch` | `chars, digit` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 1；2 | 是 |
| `client_tos_dist` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | Windows 7 SP1 HomeBasic；Windows 10Enterprise；Windows 7 SP1 Enterprise | 是 |
| `client_tos_os` | `chars, digit` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 1 | 是 |
| `client_tos_version` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | 6.1；1703； | 是 |
| `client_type` | `chars` | 7, 13, 14, 20, 21, 25, 26, 32, 33, 38, 55, 56 | win | 是 |
| `client_update_time` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2026-09-02T06:38:53Z；2026-09-02T08:50:34Z；2026-09-02T09:37:55Z | 是 |
| `collect_ip` | `chars` | 32 | 11.0.27.5 | 否 |
| `collect_time` | `chars, digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 55, 56 | 1788333849263；1788339385086；1788343548759 | 是 |
| `collect_time_date` | `chars` | 22, 32 | 20260902 | 否 |
| `collect_time_hour` | `chars` | 22, 32 | 2026090210；2026090209 | 否 |
| `computer_name` | `chars` | 1, 2, 3, 4, 5, 6, 22, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | DESKTOP-G1JPE9R；DESKTOP-NU779RJ；EDRAUTOTEST-1717 | 是 |
| `computer_working_group` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | WORKGROUP；；computer_working_groupsdd | 是 |
| `content` | `chars` | 15, 17, 29, 31 | test；终端超过264小时未关机,执行处置措施:仅提示；test  | 否 |
| `context_info` | `chars` | 52, 53 |  | 否 |
| `core_number` | `digit` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 2；4；8 | 是 |
| `create_time` | `chars, digit, time` | 1, 2, 3, 4, 5, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 14, 15, 16, 16, 17, 17, 18, 19, 20, 21, 22, 23, 24, 24, 25, 26, 27, 28, 29, 29, 30, 30, 31, 32, 33, 34, 34, 35, 35, 36, 36, 37, 37, 38, 38, 39, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 57 | 1788335100736；1788317695000；1788331747000 | 是 |
| `custom_group_paths` | `chars` | 1, 2, 3, 4, 5, 6, 22, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | ,2788715602640896192,4d67b9be1e0000c0；,2868260887305703927,4f9c3833b800d1f7；,2877377393142575643,4fdcff0b7800b21b | 是 |
| `defend_action` | `digit` | 10, 36 | 1 | 是 |
| `describe` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | HomeBasic；Ultimate；Enterprise | 是 |
| `description` | `chars` | 1, 2, 3, 4, 5, 6, 22 | IP日志检测dip；检测到\"10.46.178.15\"正在对本机进行远程RDP爆破；由于进程\"nslookup.exe\"访问了恶意域名:\"blaxaplayer.com\"，所以产生了告警。 | 是 |
| `description_i18n/en_US` | `chars` | 2, 3, 4, 5, 6, 22 | Detected that \"10.46.178.15\" is performing remote RDP brute force on this machine；Process\"nslookup.exe\" access malicious domain:\"blaxaplayer.com\", so it alerts.；It was found that user \"DESKTOP-AACOVHR$\" changed the password of user \"NetUser\". | 否 |
| `description_i18n/zh_CN` | `chars` | 2, 3, 4, 5, 6, 22 | 检测到\"10.46.178.15\"正在对本机进行远程RDP爆破；由于进程\"nslookup.exe\"访问了恶意域名:\"blaxaplayer.com\"，所以产生了告警。；发现用户\"DESKTOP-AACOVHR$\"修改了用户\"NetUser\"的密码. | 否 |
| `description_i18n/zh_TW` | `chars` | 2, 3, 4, 5, 6, 22 | 偵測到\"10.46.178.15\"正在對本機進行遠端RDP爆破；由於進程\"nslookup.exe\"訪問了惡意域名:\"blaxaplayer.com\"，所以產生了告警。；發現使用者\"DESKTOP-AACOVHR$\"修改了使用者\"NetUser\"的密碼. | 否 |
| `dev_ip` | `chars` | 32 | 11.0.27.5 | 否 |
| `dev_type` | `chars` | 32 | sdddev_type | 否 |
| `device_id` | `chars` | 56 | 180E2001555223 | 是 |
| `device_instance_path` | `chars` | 19, 27 | VID_413C&PID_8197 | 否 |
| `direction` | `chars` | 12, 34 | 2 | 否 |
| `dispose_time` | `digit` | 22 | 1788315803238 | 否 |
| `dns_host_name` | `chars` | 41 | kv501.prod.do.dsp.mp.microsoft.com | 是 |
| `dns_host_name_md5` | `chars` | 41 | 9eb812aec270a147234bf93e30fbc987 | 是 |
| `dns_query_results` | `chars` | 41 | 23.196.37.171 | 是 |
| `dns_query_status` | `chars` | 41 | 0 | 是 |
| `dns_typed` | `chars` | 41 | 1 | 是 |
| `domain` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | ；ESG.360ES.CN；ww.sdd.comdomain | 是 |
| `dst_host_name` | `chars` | 43 | http | 是 |
| `dst_hostname` | `chars` | 12, 34 | *.qq.com | 否 |
| `dst_ip` | `ip` | 12, 34 | 11.0.27.5 | 是 |
| `dst_ip_addr` | `chars` | 43 | 23.223.246.19 | 是 |
| `dst_is_ipv6` | `chars` | 43 | 0 | 是 |
| `dst_mac` | `chars` | 12, 34 | 000000000000 | 否 |
| `dst_port` | `chars, digit` | 12, 34, 43 | 80 | 是 |
| `eid` | `chars` | 56 | 63D1BF90C975470FAF6ECA0FA6D2BE34 | 是 |
| `entity_id` | `chars` | 39 | 1231313-entity_idsdd | 是 |
| `env_version` | `chars` | 57 |  | 是 |
| `event_count` | `digit` | 10, 36 | 3 | 否 |
| `event_create_time` | `time` | 13, 14, 15, 18, 19, 27, 28, 31, 32, 33 | 2026-09-02T09:31:30；2026-09-02T03:21:22；2026-09-02T09:25:06 | 是 |
| `event_date_creation` | `digit, time` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 2026-09-02T09:47:01.036；2026-09-02T09:48:47.581；2026-09-02T09:48:23.894 | 是 |
| `event_id` | `chars` | 52, 53 | 4104 | 是 |
| `event_time` | `time` | 10, 11, 35, 36 | 2026-09-02T09:11:59；2026-09-02T00:03:23 | 是 |
| `event_type` | `chars, digit` | 9, 24, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 11；process_terminate；DNS_Query | 是 |
| `execute_method_name` | `chars` | 42, 50, 51 | ；WQL | 是 |
| `execute_method_type` | `chars` | 50, 51 | WmiQuery | 是 |
| `fail_num` | `digit` | 13, 32 | 10 | 否 |
| `file_alarm_time` | `time` | 7, 38 | 2026-09-02T07:24:04.191261；2026-09-02T00:03:23 | 是 |
| `file_create_time` | `time` | 7, 38 | 2026-09-02T09:06:56；2026-09-02T02:38:57 | 是 |
| `file_date_creation` | `chars` | 48, 49 | 0 | 是 |
| `file_groups` | `chars` | 48, 49 |  | 否 |
| `file_groups_new` | `chars` | 48, 49 |  | 否 |
| `file_id` | `chars` | 55 | 974ACD69B7B145CDB198464213A51E9F | 否 |
| `file_md5` | `chars` | 48, 49 | 5d9afa5a5c717fefd1da8b9b396ad27a；32b54557216a48e84d04b3d9bf3d0ab8 | 是 |
| `file_mod` | `chars` | 48, 49 | 0 | 否 |
| `file_mod_new` | `chars` | 48, 49 | 0 | 否 |
| `file_name` | `chars` | 21, 25, 48, 49, 55 | MirrorDriver.7z；Scheduled Start；Schedule Work | 是 |
| `file_name_renamed` | `chars` | 48, 49 |  | 是 |
| `file_path` | `chars` | 7, 38, 48, 49 | C:\\Users\\zhangpeng15\\Desktop\\宏病毒样本sample\\宏病毒样本sample\\出品部门牌_Key.vbs；C:\\WINDOWS\\System32\\Tasks\\Microsoft\\Windows\\WindowsUpdate\\Scheduled Start；C:\\WINDOWS\\System32\\Tasks\\Microsoft\\Windows\\UpdateOrchestrator\\Schedule Work | 是 |
| `file_path_renamed` | `chars` | 48, 49 |  | 是 |
| `file_previous_date_creation` | `chars` | 48, 49 | 0 | 是 |
| `file_size` | `digit` | 21, 25, 55 | 348857；410583 | 是 |
| `file_transfer_direction` | `chars` | 21, 25 | 1 | 是 |
| `file_transfer_result` | `digit` | 21, 25 | 1 | 是 |
| `file_users` | `chars` | 48, 49 |  | 否 |
| `file_users_new` | `chars` | 48, 49 |  | 否 |
| `gid` | `chars` | 1, 2, 3, 4, 5, 6, 15, 22, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 4d67b9be1e0000c0；4f9c3833b800d1f7；4fdcff0b7800b21b | 是 |
| `group_info` | `{'array': 'obj'}` | 56 | [{"meta":"obj","name":"obj","value":{"Obj":{"node_id":{"meta":"chars","name":"node_id","value":{"Chars":"2803769066869751831"}},"node_name":{"meta":"chars","name":"node_name","val… | 是 |
| `group_info[0]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[0]/node_name` | `chars` | 55 | pf_2818800716439617559 | 否 |
| `group_info[0]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[0]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[0]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[10]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[10]/node_name` | `chars` | 55 | pf_2818801961560702999 | 否 |
| `group_info[10]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[10]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[10]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[11]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[11]/node_name` | `chars` | 55 | pf_2950917402323320921 | 否 |
| `group_info[11]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[11]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[11]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[12]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[12]/node_name` | `chars` | 55 | 产品研发部 | 否 |
| `group_info[12]/node_type` | `digit` | 55 | 0 | 否 |
| `group_info[12]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[12]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[13]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[13]/node_name` | `chars` | 55 | pf_2945260826946175065 | 否 |
| `group_info[13]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[13]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[13]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[14]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[14]/node_name` | `chars` | 55 | pf_2931055878184370265 | 否 |
| `group_info[14]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[14]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[14]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[15]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[15]/node_name` | `chars` | 55 | pf_2925255878045073413 | 否 |
| `group_info[15]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[15]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[15]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[16]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[16]/node_name` | `chars` | 55 | pf_2970631737564004507 | 否 |
| `group_info[16]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[16]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[16]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[17]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[17]/node_name` | `chars` | 55 | pf_2904960475236139158 | 否 |
| `group_info[17]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[17]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[17]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[18]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[18]/node_name` | `chars` | 55 | pf_2903076336702587030 | 否 |
| `group_info[18]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[18]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[18]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[19]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[19]/node_name` | `chars` | 55 | pf_2876257412405264605 | 否 |
| `group_info[19]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[19]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[19]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[1]/node_id` | `chars` | 55 | 2803769066869751831 | 否 |
| `group_info[1]/node_name` | `chars` | 55 | pf_2808379448745787415 | 否 |
| `group_info[1]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[1]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[1]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[2]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[2]/node_name` | `chars` | 55 | pf_2818800926540693527 | 否 |
| `group_info[2]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[2]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[2]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[3]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[3]/node_name` | `chars` | 55 | pf_2818800420841848855 | 否 |
| `group_info[3]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[3]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[3]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[4]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[4]/node_name` | `chars` | 55 | pf_2818800326822330391 | 否 |
| `group_info[4]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[4]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[4]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[5]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[5]/node_name` | `chars` | 55 | pf_2818800639163760663 | 否 |
| `group_info[5]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[5]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[5]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[6]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[6]/node_name` | `chars` | 55 | pf_2825804518938116201 | 否 |
| `group_info[6]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[6]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[6]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[7]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[7]/node_name` | `chars` | 55 | pf_2818800573078306839 | 否 |
| `group_info[7]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[7]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[7]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[8]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[8]/node_name` | `chars` | 55 | pf_2818800778397876247 | 否 |
| `group_info[8]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[8]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[8]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_info[9]/node_id` | `chars` | 55 | 4dedb78020000017 | 否 |
| `group_info[9]/node_name` | `chars` | 55 | pf_2818800989824352279 | 否 |
| `group_info[9]/node_type` | `digit` | 55 | 6 | 否 |
| `group_info[9]/oid` | `chars` | 55 | 2803747593140568836 | 否 |
| `group_info[9]/tree_id` | `chars` | 55 | 4dd1fa38fe000017 | 否 |
| `group_name` | `chars` | 1, 2, 3, 4, 5, 6, 15, 22, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | edr；未分组终端； | 是 |
| `group_node_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 4e33ecfae200000f；4b505991d600002904c00000；4e8609a858003ac5 | 是 |
| `group_node_name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | hy；CRH；wangyg | 是 |
| `group_node_path` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | [\"全网计算机\",\"hy\"]；[\"全网计算机\"]；[\"test\"] | 是 |
| `group_node_type` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 0；3；6;6;6;6;6;6;6;6;6;6;6;6;0;6;6;6;6;6;6;6 | 是 |
| `group_oid` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2811278348364284476；100103；2824526863441854789 | 是 |
| `group_tree_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 4e1d5f6ab000000f；4b5054c25a0004c0；4e8603d7fc003ac5 | 是 |
| `guid` | `chars` | 8, 19, 27, 37, 38 | C0953102-F942-4739-AE97-62FD849E5F65；{4D36E967-E325-11CE-BFC1-08002BE10318}；sddguidD288505E-55CA-466EBD1E-95EEE4E8F800 | 是 |
| `handle` | `chars` | 55 | 0 | 是 |
| `host_name` | `chars` | 19, 27 | DESKTOP-3162Q7H | 是 |
| `hostname` | `chars` | 57 | A0XXXXX-NC02 | 是 |
| `ie_version` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 8.0.7601.17514；11.0.15063.0；11.0.9600.19597 | 是 |
| `injected_dll` | `chars` | 42 |  | 是 |
| `inout` | `chars` | 43 | 1 | 是 |
| `installTime` | `digit` | 22 | 1788315803238 | 否 |
| `intercept_count` | `digit` | 12, 34 | 2 | 否 |
| `intercept_time` | `time` | 12, 34 | 2026-09-02T09:45:17.000779；2026-09-02T00:03:23 | 是 |
| `ioc_alerts[0][0]/alert_name_en` | `chars` | 3, 22 | AridViper APT Organization Incident | 否 |
| `ioc_alerts[0][0]/malicious_type_en` | `chars` | 3, 22 | APT Incident | 否 |
| `ioc_value` | `chars` | 1, 3, 22 | 106.115.103.130:80；blaxaplayer.com | 否 |
| `ip` | `chars` | 1, 2, 3, 4, 5, 6, 15, 22, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 11.0.27.5； | 是 |
| `is_down` | `digit` | 18, 28 | 0 | 否 |
| `is_intranet` | `chars` | 56 | 0 | 是 |
| `is_ok` | `digit` | 18, 28 | 0 | 是 |
| `is_register` | `chars` | 56 | 0 | 是 |
| `is_roam` | `chars` | 56 | 0 | 是 |
| `is_vpn` | `digit` | 18, 28 | 0 | 否 |
| `keywords` | `chars` | 52, 53 | 0x0 | 是 |
| `killings_count` | `digit` | 8, 37 | 0 | 否 |
| `last_time` | `time` | 56 | 2026-09-02T06:52:23.001776612 | 是 |
| `level` | `digit` | 13, 32, 55 | 3；0 | 否 |
| `local_file_is_exists` | `digit` | 55 | 0 | 是 |
| `local_file_path` | `chars` | 55 | 外部数据管理平台运营商接口迁移设计方案v1(1).docx | 是 |
| `log_id` | `chars` | 22 | 567ad2b6fc9342ffbefc88b94c0d3b8c | 否 |
| `log_report_type` | `chars` | 56 | 1 | 是 |
| `logger` | `chars` | 57 |  | 是 |
| `login_account` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | zhangpeng15；Administrator；tianqing | 是 |
| `login_ip` | `chars` | 45 |  | 否 |
| `login_port` | `digit` | 45 | 0 | 否 |
| `login_state` | `chars` | 45 | logoff successed | 否 |
| `login_type` | `digit` | 45 | 3 | 否 |
| `login_user` | `chars` | 24, 25, 26, 32, 34, 35, 36, 37 | sddlogin_user；login_usersdd | 是 |
| `login_user/create_time` | `chars` | 14, 33 | 2026-09-02T01:49:11Z；2026-09-02T01:59:11Z | 否 |
| `login_user/staff_id/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `login_user/staff_id/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `login_user/staff_id/id` | `chars` | 14, 33 | 2727659537365729737 | 否 |
| `login_user/update_time` | `chars` | 14, 33 | 2026-09-02T01:21:35Z；2026-09-02T01:22:35Z | 否 |
| `mac` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 00-0C-29-BC-5C-73；00-50-56-81-E8-1C；e8-6a-64-e0-05-6d | 是 |
| `main` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | Windows 7 SP1；Windows 10；Windows 10 | 是 |
| `malicious_family` | `chars` | 1, 3, 22 | Generic Trojan；Unknown | 否 |
| `malicious_type` | `chars` | 1, 3, 22 | 远控木马；定向攻击 | 否 |
| `md5` | `chars` | 7, 10, 36, 38, 54 | b4b7b2baf26fc319ef817cb95d33ab59；；c41f6e3a415d744ec7533127eb64e3d5 | 是 |
| `memory_size` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 2047；6143；16383 | 是 |
| `mid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 916fb9cf5509058e723735a7414af82d274bcf72c4c839e0644d8e86aa292a1b；ec80b820d87d7cd7ac916240bcdff7215ae3118feaf070c13afbf06e69af4eb3；81a15464af48af9f7fc8652fd820f9a75724c678e2920d7d5e7317fc57a2e900 | 是 |
| `mode` | `chars, digit` | 15, 31, 31 | 0 | 是 |
| `name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 33, 34, 35, 36, 37, 38, 56 | WIN-UMAG4B1GGKV；Test-shifang-Win7；QAX02V | 是 |
| `need_reboot` | `chars` | 7, 38 | 0 | 是 |
| `net_dom` | `chars` | 32 | sddnet_dom | 否 |
| `net_out_ip` | `chars` | 18, 28 | 11.0.27.5 | 否 |
| `network_connection_initiated` | `chars` | 43 | 0 | 是 |
| `network_protocol` | `chars` | 43 | tcp | 是 |
| `nic_list` | `{'array': 'auto'}, {'array': 'chars'}` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | []；[{"meta":"chars","name":"nic_list","value":{"Chars":"ensp1s-eno1"}}]；[{"meta":"chars","name":"nic_list","value":{"Chars":"ensp1-09"}}] | 是 |
| `node_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 2814380010620583951；2713465372446557376；2829107104009173701 | 是 |
| `node_name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | hy；CRH；wangyg | 是 |
| `node_type` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 0；3 | 是 |
| `not_fix_num` | `digit` | 13, 32 | 10 | 否 |
| `not_num` | `digit` | 13, 32 | 0 | 否 |
| `object` | `chars` | 9, 10, 24, 36 | hkey_local_machine\\software\\microsoft\\windows\\currentversion\run\\[testkey:set->testvalue]；172.104.73.9 | 否 |
| `occur_time` | `digit` | 22 | 1788315803238 | 否 |
| `oid` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 2811278348364284476；100103；2824526863441854789 | 是 |
| `op` | `digit` | 13, 32 | 1 | 是 |
| `op_level` | `chars` | 23, 39 | 1 | 是 |
| `op_type` | `chars` | 23, 39 | 106 | 是 |
| `operation_time` | `chars` | 56 | 1788331940 | 是 |
| `operation_type` | `chars` | 55 | 0 | 是 |
| `operator` | `chars` | 23, 39 | 2802480805320851645 | 是 |
| `operator_name` | `chars` | 23, 39 | system001 | 是 |
| `origin_create_time` | `digit` | 38 | 1788316742 | 否 |
| `origin_killchain` | `chars` | 1, 3, 22 | general；c2 | 否 |
| `os` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 0 | 是 |
| `os_bit` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 0；1 | 是 |
| `os_type` | `chars, digit` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 1 | 否 |
| `other_type` | `chars` | 22 | flow_skylar_edr_alert_log | 是 |
| `out_permission` | `chars` | 56 | 2 | 是 |
| `out_valid_day` | `chars` | 56 | 0 | 是 |
| `out_valid_max_times` | `chars` | 56 | 0 | 是 |
| `outreach_address` | `chars` | 18, 28 | baidu.com | 否 |
| `params_id` | `chars` | 20, 21, 25, 26 | 4e3bdc5fb000001f00100000；4e3be01ab600001f00100000 | 是 |
| `pass_num` | `digit` | 13, 32 | 17 | 否 |
| `path` | `chars` | 15, 23, 31, 39 | D:\\PROGRAMDATA；设置系统管理/系统设置/数据导出 | 是 |
| `path3` | `chars` | 15, 16, 17, 19, 27, 29, 30, 31 | ；path3 | 否 |
| `path_level1` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 全网计算机；test；全网终端 | 是 |
| `path_level10` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level10；sdddddpath_level10 | 是 |
| `path_level2` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | hy；CRH；wangyg | 是 |
| `path_level3` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 18, 20, 21, 24, 25, 26, 28, 32, 33, 34, 35, 36, 37, 38, 55, 56 | hy；CRH(test)；wangyg | 是 |
| `path_level4` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | hy(本级)；；wangyg(本级) | 是 |
| `path_level5` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level5；产品研发部(本级) | 是 |
| `path_level6` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level6 | 是 |
| `path_level7` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level7 | 是 |
| `path_level8` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level8 | 是 |
| `path_level9` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 55, 56 | ；path_level9 | 是 |
| `payload` | `chars` | 57 |  | 是 |
| `permission` | `chars, digit` | 12, 15, 31, 34 | 0；1 | 是 |
| `pid` | `chars, digit` | 19, 27, 56, 57 | 2134；0B6F；0 | 是 |
| `powershell_create_time` | `time` | 52, 53 | 2026-09-01T20:10:07.744 | 是 |
| `powershell_payload` | `chars` | 52, 53 |  | 是 |
| `process_command_line` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | \\??\\C:\\WINDOWS\\system32\\conhost.exe 0xffffffff -ForceV1；C:\\WINDOWS\\System32\\svchost.exe -k NetworkService -p -s DoSvc；C:\\WINDOWS\\system32\\services.exe | 是 |
| `process_company` | `chars` | 40, 46, 47 | Microsoft Corporation | 是 |
| `process_copyright` | `chars` | 40, 46, 47 |  | 是 |
| `process_create_time` | `chars` | 40, 46, 47 | 1788342414434；1788317131776；1788317000704 | 是 |
| `process_current_directory` | `chars` | 40, 46, 47 | C:\\WINDOWS；C:\\WINDOWS\\system32\\ | 是 |
| `process_description` | `chars` | 40, 46, 47 | Console Window Host；WMIProviderHost | 是 |
| `process_details` | `{'array': 'obj'}` | 1, 2, 3, 4, 5, 6, 22 | [{"meta":"obj","name":"obj","value":{"Obj":{"is_alert_trigger":{"meta":"bool","name":"is_alert_trigger","value":{"Bool":true}},"process_command_line":{"meta":"chars","name":"proce…；[{"meta":"obj","name":"obj","value":{"Obj":{"child_process_details":{"meta":{"array":"obj"},"name":"child_process_details","value":{"Array":[{"meta":"obj","name":"obj","value":{"O… | 是 |
| `process_file_shortcut` | `chars` | 40, 46, 47 |  | 否 |
| `process_guid` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 3cce505ecc4f1c7666b3d9d10780517f；b4342e1c3a3f6ec230b267b47b5975c9；9b131f038a832de417c1fb69b7bed530 | 是 |
| `process_id` | `chars, digit` | 15, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | test；testsdd ；21888 | 是 |
| `process_integrity_level` | `chars` | 40, 46, 47 | System | 是 |
| `process_internal_name` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | ConHost；svchost.exe；services.exe | 是 |
| `process_md5` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 0f568f6c821565ab9ff45c7457953789；7469cc568ad6821fd9d925542730a7d8；4eacbe64bb1e7d58e8a26340ed1c7cbd | 是 |
| `process_name` | `chars` | 15, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 57 | chrome.exe；chrome.exe ；conhost.exe | 是 |
| `process_original_name` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 57 | CONHOST.EXE；svchost.exe；services.exe | 是 |
| `process_parent_command_line` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | \"gpupdate.exe\" /target:computer；C:\\WINDOWS\\system32\\services.exe；wininit.exe | 是 |
| `process_parent_guid` | `chars` | 40, 46, 47 | ee87e43d28587ff02591eb39fa43ab15；d22b3fbcb9e77cb86834f6a18e2e0f68 | 是 |
| `process_parent_id` | `chars` | 40, 46, 47 | 21780；844 | 是 |
| `process_parent_internal_name` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | GPUpdate.exe；services.exe；WinInit | 是 |
| `process_parent_name` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | gpupdate.exe；services.exe；wininit.exe | 是 |
| `process_parent_original_name` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | GPUpdate.exe；services.exe；WinInit.exe | 是 |
| `process_parent_path` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | C:\\Windows\\System32\\gpupdate.exe；C:\\Windows\\System32\\services.exe；C:\\Windows\\System32\\wininit.exe | 是 |
| `process_parent_sign` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | Microsoft Windows；Microsoft Windows Publisher；MicrosoftWindowsPublisher | 是 |
| `process_path` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | C:\\Windows\\System32\\conhost.exe；C:\\Windows\\System32\\svchost.exe；C:\\Windows\\System32\\services.exe | 是 |
| `process_pparent_command_line` | `chars` | 40, 46, 47 | C:\\WINDOWS\\system32\\svchost.exe -k netsvcs -p -s Schedule；C:\\WINDOWS\\system32\\services.exe | 是 |
| `process_pparent_name` | `chars` | 40, 46, 47 | svchost.exe；services.exe | 是 |
| `process_pparent_path` | `chars` | 40, 46, 47 | C:\\Windows\\System32\\svchost.exe；C:\\Windows\\System32\\services.exe | 是 |
| `process_product` | `chars` | 40, 46, 47 | Microsoft® Windows® Operating System；Microsoft®Windows®OperatingSystem | 是 |
| `process_root_guid` | `chars` | 40, 46, 47 |  | 是 |
| `process_root_id` | `chars` | 40, 46, 47 | 0 | 是 |
| `process_sha1` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | f948a4c5e01a74b17d0f966615834ba76dc1badc；e4e3f6bbad17b41a42687b3d75ade4a10b0870ec；6703d48349de8c836c0eaffac5cfac7679da7f60 | 是 |
| `process_sign` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | Microsoft Windows；Microsoft Windows Publisher；MicrosoftWindows | 是 |
| `process_terminate_time` | `chars` | 40, 46, 47 | 1788342421036；1788317262848；0 | 是 |
| `process_user` | `chars` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | NT AUTHORITY\\NETWORK SERVICE；NT AUTHORITY\\SYSTEM；NTAUTHORITY\\NETWORKSERVICE | 是 |
| `process_version` | `chars` | 40, 43, 46, 47 | 10.0.19041.4355 (WinBuild.160101.0800)；；10.0.19041.3636(WinBuild.160101.0800) | 是 |
| `protect_action` | `digit` | 11, 35 | 0 | 否 |
| `protect_details` | `digit` | 11, 35 | 0 | 是 |
| `protect_type` | `digit` | 16, 30 | 1 | 否 |
| `protocol` | `chars` | 1, 3, 12, 22, 34 | TCP；DNS；1 | 是 |
| `raw_msg` | `chars` | 32 | sddraw_msg | 否 |
| `registry_key_path` | `chars` | 44 | \\REGISTRY\\MACHINE\\SYSTEM\\ControlSet001\\Services\\wuauserv | 是 |
| `registry_key_path_renamed` | `chars` | 44 |  | 是 |
| `registry_value_details` | `chars` | 44 | 2 | 是 |
| `registry_value_details_new` | `chars` | 44 | 2 | 是 |
| `registry_value_name` | `chars` | 44 | Start | 是 |
| `registry_value_size` | `digit` | 44 | 4 | 否 |
| `registry_value_size_new` | `digit` | 44 | 4 | 否 |
| `registry_value_type` | `chars` | 44 | 4 | 是 |
| `reject` | `digit` | 14, 33 | 0 | 否 |
| `release_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 6.1；；1703 | 是 |
| `remote_file_path` | `chars` | 55 | /data/liaoqq/lqq//外部数据管理平台运营商接口迁移设计方案v1(1).docx | 否 |
| `remote_initiator` | `chars` | 20, 21, 25, 26 | 0 | 是 |
| `remote_reason` | `chars` | 20, 26 | ceshi | 是 |
| `remote_result` | `digit` | 20, 26 | 1 | 是 |
| `remote_time` | `time` | 20, 26 | 1970-01-01T00:00:51 | 是 |
| `removable_device` | `chars` | 48, 49 | 0 | 是 |
| `report_ip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 11.0.27.5； | 是 |
| `report_ipv6` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | ；2004::2000；2003::2003 | 是 |
| `report_time` | `time` | 25, 26, 55 | 2026-09-02T00:50:38；2026-09-02T02:42:59 | 是 |
| `report_type` | `digit` | 15, 31 | 1 | 否 |
| `result` | `chars` | 7, 8, 9, 13, 14, 16, 19, 24, 27, 30, 31, 32, 33, 37, 38, 55, 56 | 1；4；0 | 是 |
| `risk_detail` | `chars` | 10, 36 | DriveTheLife CC IP | 否 |
| `risk_file` | `chars` | 10, 36 | ；C:\\Users\\Administrator\\Desktop\\PCHunter64.exe | 否 |
| `risky_source/disposal_advice` | `chars` | 5, 6, 22 | 对终端进行断网操作，以避免影响其他终端 | 否 |
| `risky_source/disposal_advice_i18n/en_US` | `chars` | 5, 6, 22 | Disconnect the terminal to prevent it from affecting other terminals | 否 |
| `risky_source/disposal_advice_i18n/zh_CN` | `chars` | 5, 6, 22 | 对终端进行断网操作，以避免影响其他终端 | 否 |
| `risky_source/disposal_advice_i18n/zh_TW` | `chars` | 5, 6, 22 | 對終端進行斷網操作，以避免影響其他終端 | 否 |
| `risky_source/ip` | `chars` | 5, 6, 22 | 11.0.27.5 | 否 |
| `risky_source/mac` | `chars` | 22 | 00-50-56-81-F3-30 | 否 |
| `rule` | `chars` | 19, 27 | test | 否 |
| `rule_id` | `chars` | 1, 2, 3, 4, 5, 6, 12, 22, 34 | 99.0.0003；41.0.0198；99.0.0001.tde_ioc | 是 |
| `rule_name` | `chars` | 12, 34 | test | 否 |
| `scan_type` | `chars` | 8, 37 | customize_scan | 是 |
| `scanned_files_count` | `digit` | 8, 37 | 2010 | 否 |
| `scanners` | `chars` | 7, 8, 37, 38 | qce；qce,qowl,qde,qre | 是 |
| `scope` | `digit` | 14, 33 | 9005 | 否 |
| `score` | `digit` | 13, 14, 32, 33 | 90；1 | 否 |
| `script_command` | `chars` | 52, 53 | $global:?；{ $_.CompatibleID -and $_.CompatibleID.Contains('USB\\Class_07&SubClass_01&Prot_02') } | 是 |
| `script_id` | `chars` | 52, 53 | 12e821ca-0d5c-409a-8bbf-fa39567d4d70；9ca69000-9c24-42db-8311-41bd414f64e3 | 是 |
| `search_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 55, 56 | 2715651939760080161_2811278348364284476_4e1d5f6ab000000f_2814380010620583951_4e33ecfae200000f；2643739354052240311_100103_4b5054c25a0004c0_2713465372446557376_4b505991d600002904c00000；2715651939760080161_2824526863441854789_4e8603d7fc003ac5_2829107104009173701_4e8609a858003ac5 | 是 |
| `sectors_data[0]/key/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `sectors_data[0]/key/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `sectors_data[0]/key/id` | `chars` | 14, 33 | 2727659524106879433 | 否 |
| `sectors_data[0]/state` | `bool` | 14, 33 | True | 否 |
| `security_id` | `chars` | 52, 53 | S-1-5-18 | 是 |
| `serial_num` | `chars` | 32 | sddserial_num | 否 |
| `severity` | `chars` | 1, 2, 3, 4, 5, 6, 22, 38 | 4；2；3 | 是 |
| `sha1` | `chars` | 7, 10, 36, 38 | bf629dd7792044c8701d6939e66fe1e40fcba43d；；d3b2c7ee1f4c7ca60d14ae1938182688dbc55800 | 是 |
| `sn` | `chars` | 22 | 271565193976001234-2838024086184001234 | 否 |
| `source` | `chars` | 23, 39 | 奇安信天擎终端安全管理系统 | 是 |
| `source_process_command_line` | `chars` | 50, 51 | C:\\WINDOWS\\System32\\svchost.exe -k LocalServiceNetworkRestricted -p -s wscsvc | 是 |
| `source_process_guid` | `chars` | 50, 51 | f52e435f6b8d103c9a19692766bb39f9；d3b466656fba1648132f331ebbb6f711 | 是 |
| `source_process_id` | `chars` | 50, 51 | 5528；2648 | 是 |
| `source_process_md5` | `chars` | 50, 51 | 7469cc568ad6821fd9d925542730a7d8 | 是 |
| `source_process_name` | `chars` | 50, 51 | svchost.exe | 是 |
| `source_process_path` | `chars` | 50, 51 | svchost.exe | 是 |
| `source_thread_id` | `chars` | 50, 51 | 3360；4308 | 否 |
| `source_thread_module_path` | `chars` | 50, 51 |  | 否 |
| `src_host_name` | `chars` | 43 | unknown | 是 |
| `src_ip` | `ip` | 12, 34 | 11.0.27.5 | 是 |
| `src_ip_addr` | `chars` | 43 | 172.16.12.12 | 是 |
| `src_is_ipv6` | `chars` | 43 | 0 | 是 |
| `src_log_type` | `chars` | 56 | 1 | 是 |
| `src_mac` | `chars` | 12, 34 | 000000000000 | 否 |
| `src_port` | `digit` | 12, 34, 43 | 49881；57415 | 是 |
| `ssid_log_type` | `digit` | 16, 30 | 1 | 是 |
| `ssid_name` | `chars` | 16, 30 | test | 否 |
| `staff_name` | `chars` | 15, 31 | tianqing | 否 |
| `start_time` | `time` | 8, 37 | 2026-09-02T08:56:06.663364；2026-09-02T00:03:23 | 是 |
| `state` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 0 | 是 |
| `status` | `chars` | 1, 2, 3, 4, 5, 6, 22, 23, 39 | 0；2；3 | 是 |
| `sub_task_id` | `digit` | 57 | 0 | 是 |
| `subject` | `chars` | 9, 24 | iexplore.exe | 是 |
| `subject_path` | `chars` | 9, 24 | ；c:\\program files\\microsoft office\\office15\\winword.exe | 否 |
| `subject_process` | `chars` | 10, 36 | C:\\Program Files\\Internet Explorer\\iexplore.exe | 否 |
| `supplier` | `chars` | 56 | sony | 是 |
| `sync_time` | `digit` | 7, 38 | 1788333849；1788316736 | 否 |
| `sys_space` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 45565；32061；31163 | 是 |
| `syslog_topic` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 54, 55, 56 | antivirus_virus；antivirus_scan；attack_protection_log | 是 |
| `system_language` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | zh-JT；2052 | 是 |
| `tactic` | `chars` | 1, 2, 3, 4, 5, 6, 22 | ；Credential Access；Exfiltration | 是 |
| `tactic_id` | `chars` | 2, 3, 4, 5, 6, 22 | TA0006；TA0010；TA0003 | 否 |
| `target_device` | `chars` | 48, 49 |  | 否 |
| `target_process_guid` | `chars` | 42 | a6a4e1ff66de42a7ec2477f188f04d96 | 是 |
| `target_process_id` | `chars` | 42 | 6688 | 是 |
| `target_process_md5` | `chars` | 42 | 8bfd0993e6af9b71f6ec20967e7f4e66 | 是 |
| `target_process_path` | `chars` | 42 | C:\\Windows\\servicing\\TrustedInstaller.exe | 是 |
| `target_process_sign` | `chars` | 42 | Microsoft Windows | 是 |
| `target_thread_address` | `digit` | 42 | 140701423552944 | 否 |
| `target_thread_args` | `chars` | 42 | 718250356736 | 否 |
| `target_thread_id` | `digit` | 42 | 17716 | 是 |
| `target_thread_module_path` | `chars` | 42 | C:\\Windows\\servicing\\TrustedInstaller.exe | 否 |
| `task` | `chars` | 13, 14, 32, 33 | {601E663F-A118-4C74-B60C-BC86CF75BDFF}；{9546E589-97EA-42FF-BCDD-6FD76A1C7D9B} | 否 |
| `task_id` | `digit` | 57 | 0 | 是 |
| `technique` | `chars` | 1, 2, 3, 4, 5, 6, 22 | ；Brute Force；Exfiltration Over C2 Channel | 是 |
| `technique_id` | `chars` | 2, 3, 4, 5, 6, 22 | T1110；T1041；T1098 | 否 |
| `terminal_confirm` | `chars` | 20, 26 | 1 | 是 |
| `thread_id` | `digit` | 52, 53 | 14728；17376 | 是 |
| `threatens_count` | `digit` | 8, 37 | 0 | 否 |
| `time_used` | `digit` | 8, 37 | 17000000000；17000000001 | 否 |
| `timestamp` | `chars, digit, time` | 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 2026-09-02T09:46:21；2026-09-02T09:48:47；2026-09-02T09:47:44 | 是 |
| `tracert` | `chars` | 18, 28 | 到目的主机[36.112.17.98]的路由\r\n10.95.89.1\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超时\r\n请求超… | 否 |
| `transfer_channel` | `chars` | 55 | 4 | 是 |
| `transfer_method` | `chars` | 55 | upload_to_site | 是 |
| `tree_id` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 4e1d5f6ab000000f；4b5054c25a0004c0；4e8603d7fc003ac5 | 是 |
| `trigger_mode` | `digit` | 7, 8, 9, 10, 24, 36, 37, 38 | 2；0；20 | 是 |
| `type` | `chars, digit` | 1, 2, 3, 4, 5, 6, 15, 22, 31, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | edr_alert；1；process_details | 是 |
| `update_time` | `time` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 | 2026-09-02T06:38:53；2026-09-02T08:50:34；2026-09-02T09:37:55 | 是 |
| `usb_status` | `chars` | 56 | 0 | 是 |
| `usb_type` | `chars` | 55, 56 | 0；1 | 是 |
| `user_create_time` | `chars, digit` | 14, 25, 26, 32, 33, 38 | 2026-09-02T06:22:57.864168Z；2026-09-02T09:50:36Z；2026-09-02T09:51:40Z | 是 |
| `user_data` | `chars` | 52, 53 |  | 是 |
| `user_email` | `chars` | 14, 25, 26, 32, 33 | qinxin@qianxin.com；sdd@qianxin.com | 是 |
| `user_group_id` | `chars` | 14, 25, 26, 32, 33 | 2727659524106879433；user_group_idsdd；sdduser_group_id | 否 |
| `user_group_info` | `chars` | 24, 25, 26, 32, 34, 35, 36, 37 | sdduser_group_info；user_group_infosdd | 是 |
| `user_group_info[0]/meta/ancestor_ids[0]/id` | `chars` | 14, 33 | 0 | 否 |
| `user_group_info[0]/meta/ancestor_ids[1]/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `user_group_info[0]/meta/ancestor_ids[1]/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `user_group_info[0]/meta/ancestor_ids[1]/id` | `chars` | 14, 33 | 2727570280632287594 | 否 |
| `user_group_info[0]/meta/ancestor_ids[2]/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `user_group_info[0]/meta/ancestor_ids[2]/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `user_group_info[0]/meta/ancestor_ids[2]/id` | `chars` | 14, 33 | 2727659524080009673 | 否 |
| `user_group_info[0]/meta/ancestor_ids[3]/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `user_group_info[0]/meta/ancestor_ids[3]/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `user_group_info[0]/meta/ancestor_ids[3]/id` | `chars` | 14, 33 | 2727659524106813897 | 否 |
| `user_group_info[0]/meta/ancestor_names[0]` | `chars` | 14, 33 | ；sddancestor_names | 否 |
| `user_group_info[0]/meta/ancestor_names[1]` | `chars` | 14, 33 | 组织架构 | 否 |
| `user_group_info[0]/meta/ancestor_names[2]` | `chars` | 14, 33 | Staff User | 否 |
| `user_group_info[0]/meta/ancestor_names[3]` | `chars` | 14, 33 | 产品管理委员会 | 否 |
| `user_group_info[0]/meta/create_time` | `chars` | 14, 33 | 2026-09-02T06:22:50Z | 否 |
| `user_group_info[0]/meta/creator_id/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `user_group_info[0]/meta/creator_id/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `user_group_info[0]/meta/creator_id/id` | `chars` | 14, 33 | 0 | 否 |
| `user_group_info[0]/meta/desc` | `chars` | 14, 33 | ；descsdd | 否 |
| `user_group_info[0]/meta/has_children` | `bool` | 14, 33 | False | 否 |
| `user_group_info[0]/meta/is_root` | `bool` | 14, 33 | False | 否 |
| `user_group_info[0]/meta/leader_ids[0]` | `chars` | 33 | 111 | 否 |
| `user_group_info[0]/meta/leader_ids[1]` | `chars` | 33 | sdd232leader_ids | 否 |
| `user_group_info[0]/meta/name` | `chars` | 14, 33 | 创新BG | 否 |
| `user_group_info[0]/meta/order` | `digit` | 14, 33 | 1 | 否 |
| `user_group_info[0]/meta/parent_id/asset_id/id` | `chars` | 14, 33 | 100231 | 否 |
| `user_group_info[0]/meta/parent_id/asset_id/oid` | `chars` | 14, 33 | 2653788242175861718 | 否 |
| `user_group_info[0]/meta/parent_id/id` | `chars` | 14, 33 | 2727659524106813897 | 否 |
| `user_group_info[0]/meta/source` | `chars` | 14, 33 | THIRD | 否 |
| `user_group_info[0]/meta/state` | `chars` | 14, 33 | ENABLE | 否 |
| `user_group_info[0]/meta/third_id` | `chars` | 14, 33 | bc3e699f02c7d7488f31dba79a9fae5c | 否 |
| `user_group_info[0]/meta/third_parent_id` | `chars` | 14, 33 | ；third_parent_idsdd | 否 |
| `user_group_info[0]/meta/update_time` | `chars` | 14, 33 | 2026-09-02T06:22:50Z；2026-09-02T06:22:52Z | 否 |
| `user_group_info[0]/version` | `chars` | 14, 33 | 32760956988948741 | 否 |
| `user_group_names` | `chars` | 14, 25, 26, 32, 33 | 创新BG；user_group_namessdd | 是 |
| `user_id` | `chars` | 14, 25, 26, 32, 33 | 2727659537365729737；12321313sdd；2323213131 | 是 |
| `user_info` | `chars` | 24, 25, 26, 32, 34, 35, 36, 37 | sdduser_info；user_infosdd；sddlogin_info | 是 |
| `user_info/create_time` | `chars` | 14, 33 | 2026-09-02T06:22:57.864168Z | 否 |
| `user_info/email` | `chars` | 14, 33 | qinxin@qianxin.com | 否 |
| `user_info/mobile_phone/country_code` | `digit` | 14, 33 | 0 | 否 |
| `user_info/mobile_phone/number` | `chars` | 14, 33 | ；18811384000 | 否 |
| `user_info/real_name` | `chars` | 14, 33 | 秦鑫 | 否 |
| `user_info/source_factor` | `chars` | 14, 33 | third | 否 |
| `user_info/source_factor_id` | `chars` | 14, 33 | 2727659512101077449 | 否 |
| `user_info/source_factor_name` | `chars` | 14, 33 | ；source_factor_namesdd | 否 |
| `user_info/state` | `chars` | 14, 33 | ENABLE | 否 |
| `user_info/third_id` | `chars` | 14, 33 | 24524516771fdf9f00524f89bce1e30f | 否 |
| `user_info/update_time` | `chars` | 14, 33 | 2026-09-02T01:21:35.023683Z | 否 |
| `user_info/user_name` | `chars` | 14, 33 | qinxin | 否 |
| `user_logon_id` | `chars` | 40, 46, 47 | S-1-5-20 | 是 |
| `user_mobile_phone_country_code` | `chars, digit` | 14, 25, 26, 32, 33 | 0；86；+86 | 是 |
| `user_mobile_phone_number` | `chars, digit` | 14, 25, 26, 32, 33 | ；18811384000 | 是 |
| `user_real_name` | `chars` | 14, 25, 26, 32, 33 | 秦鑫；user_real_namesdd；sdd_real_name | 是 |
| `user_session_id` | `chars` | 40, 46, 47 | 0 | 是 |
| `user_source_factor` | `chars` | 14, 25, 26, 32, 33 | third；sdduser_source_factor；user_source_factor | 是 |
| `user_source_factor_id` | `chars` | 14, 25, 26, 32, 33 | 2727659512101077449；user_source_factor_idsdd | 是 |
| `user_source_factor_name` | `chars` | 14, 25, 26, 32, 33 | ；user_source_factor_namesdd；user_source_factor_name | 是 |
| `user_state` | `chars, digit` | 14, 25, 26, 32, 33 | ENABLE；1；user_statesdd | 是 |
| `user_third_id` | `chars` | 14, 25, 26, 32, 33 | 24524516771fdf9f00524f89bce1e30f；user_third_idsdd；user_third_idssd | 是 |
| `user_update_time` | `chars, digit` | 14, 25, 26, 32, 33, 38 | 2026-09-02T01:21:35.023683Z；2026-09-02T09:53:36Z；2026-09-02T09:50:40Z | 是 |
| `user_user_name` | `chars` | 14, 25, 26, 32, 33 | qinxin；user_user_namesdd；sdduser_user_name | 否 |
| `uuid` | `chars` | 23, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 57 | 607d65f6-3cb8-4066-80ac-5040b9ad8b17；C349D9C7-874E-4498-A87C-48D1B9630A93；E5B067C7-EBE2-4E97-9DC9-590E6600B5FC | 是 |
| `vid` | `chars` | 19, 27, 56 | 12738；12738 ；054C | 是 |
| `virus_name` | `chars` | 7, 38 | Adware.Agent.30f0fd07 | 是 |
| `virus_type` | `chars` | 7, 38 | adware | 是 |
| `visit_domain` | `chars` | 11, 35 | jsssh.cn | 否 |
| `visit_ip` | `chars` | 11, 35 | 11.0.27.5 | 是 |
| `wmi_consumer_destination` | `chars` | 50, 51 |  | 是 |
| `wmi_consumer_name` | `chars` | 50, 51 |  | 是 |
| `wmi_consumer_type` | `chars` | 50, 51 |  | 是 |
| `wmi_filter_name` | `chars` | 50, 51 |  | 是 |
| `wmi_filter_wql` | `chars` | 50, 51 | SELECT * FROM __InstanceOperationEvent WHERE TargetInstance ISA 'AntiVirusProduct' OR TargetInstance ISA 'FirewallProduct' OR TargetInstance ISA 'AntiSpywareProduct' | 是 |
| `wmi_namespace` | `chars` | 50, 51 |  | 是 |
| `wmi_operation` | `chars` | 50, 51 |  | 是 |
| `wmi_wql_extend` | `chars` | 50, 51 |  | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `cs_op_log` | `asset_id`, `asset_oid`, `client_ip`, `create_time`, `entity_id`, `op_level`, `op_type`, `operator`, `operator_name`, `path`, `status`, `uuid` |
| `data_breach_event` | `asset_id`, `asset_oid`, `cachet`, `cachet_count`, `channel_id`, `channelitem_id`, `client_id`, `client_ip`, `client_report_ip`, `create_time`, `dest_ext`, `dest_ip`, `details`, `event_id`, `event_time`, `file_download_urls`, `file_md5s`, `file_names`, `file_postions`, `file_sizes`, `hit_number`, `ip`, `mac`, `matchrule_contents`, `matchrule_name`, `matchrule_number`, `mid`, `opt_flag`, `report_ip`, `severity`, `severity_name`, `severity_weight`, `source_ext`, `syslog_topic`, `timestamp` |
| `edr_account_change` | `account_name`, `account_user`, `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_report_ip`, `computer_name`, `create_time`, `custom_group_paths`, `env_version`, `event_date_creation`, `event_type`, `gid`, `group_name`, `hostname`, `ip`, `logger`, `mac`, `mid`, `payload`, `pid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `sub_task_id`, `task_id`, `timestamp`, `type`, `uuid` |
| `edr_alert_log` | `alert_id`, `alert_name`, `asset_id`, `asset_oid`, `category_id`, `client_id`, `client_login_user`, `compromise_status_cd`, `computer_name`, `custom_group_paths`, `description`, `gid`, `group_name`, `ip`, `mac`, `mid`, `other_type`, `process_details`, `report_ip`, `risky_source`, `rule_id`, `severity`, `status`, `tactic`, `technique` |
| `edr_antivirus_scan` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scan_type`, `scanners`, `sha1`, `start_time`, `state`, `sys_space`, `system_language`, `tree_id`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_antivirus_virus` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `severity`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_attack_protection` | `activation`, `asset_id`, `asset_oid`, `attack_time`, `attack_type`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `tree_id`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_baseline_check_detail` | `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_create_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_baseline_check_result` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_create_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `op`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_dns_access` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `dns_host_name`, `dns_host_name_md5`, `dns_query_results`, `dns_query_status`, `dns_typed`, `event_date_creation`, `event_type`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_driver_file_load` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `file_company_name`, `file_description`, `file_is_signed`, `file_md5`, `file_name`, `file_original_name`, `file_path`, `file_product_name`, `file_sign`, `file_sign_status`, `file_version`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_energy_manage_log` | `action`, `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `report_time`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_external_device_alarm` | `action`, `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_create_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `host_name`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_file_audit` | `asset_id`, `asset_oid`, `audit_type`, `behavior`, `client_id`, `client_ip`, `client_login_account`, `client_mac`, `client_mid`, `client_name`, `client_os_version_build_version`, `client_os_version_describe`, `client_os_version_main`, `client_os_version_release_id`, `client_report_ip`, `client_type`, `collect_time`, `create_time`, `file_name`, `file_size`, `group_node_id`, `group_node_name`, `group_node_path`, `handle`, `local_file_is_exists`, `local_file_path`, `operation_type`, `path_level1`, `path_level2`, `path_level3`, `path_level4`, `process_name`, `report_time`, `result`, `syslog_topic`, `transfer_channel`, `transfer_method`, `upload_url`, `usb_type` |
| `edr_file_op` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_report_ip`, `computer_name`, `create_time`, `custom_group_paths`, `env_version`, `event_date_creation`, `file_date_creation`, `file_md5`, `file_name`, `file_name_renamed`, `file_path`, `file_path_renamed`, `file_previous_date_creation`, `gid`, `group_name`, `hostname`, `ip`, `logger`, `mac`, `mid`, `payload`, `pid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `removable_device`, `report_ip`, `sub_task_id`, `task_id`, `timestamp`, `type`, `uuid` |
| `edr_file_trans` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `file_date_creation`, `file_md5`, `file_name`, `file_path`, `file_sha1`, `file_size`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_fileless_script_behavior_event` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `execute_method_argc`, `execute_method_args`, `execute_method_name`, `execute_method_type`, `executed_command_line`, `file_md5`, `file_name`, `file_path`, `gid`, `group_name`, `ip`, `mac`, `mid`, `operation_memory_size`, `process_command_line`, `process_granted_access`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `script_file_context`, `script_file_md5`, `script_file_path`, `target_process_command_line`, `target_process_md5`, `target_process_name`, `target_process_path`, `target_process_sign`, `target_thread_id`, `timestamp`, `type`, `url_context` |
| `edr_firewall` | `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `dst_ip`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `intercept_time`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `src_ip`, `state`, `sys_space`, `system_language`, `tree_id`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_im_audit` | `action`, `asset_id`, `asset_oid`, `chat_message`, `client_id`, `client_ip`, `client_mac`, `client_report_ip`, `create_time`, `event_detail`, `file_size`, `ip`, `local_account`, `message_type`, `process_name`, `remote_account`, `report_ip`, `report_time`, `software_name`, `syslog_topic` |
| `edr_image_file_load` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `file_company_name`, `file_description`, `file_internal_name`, `file_is_signed`, `file_md5`, `file_name`, `file_original_name`, `file_path`, `file_product_name`, `file_sign`, `file_sign_status`, `file_version`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_ip_access` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `dst_host_name`, `dst_ip_addr`, `dst_is_ipv6`, `dst_port`, `event_date_creation`, `event_type`, `gid`, `group_name`, `inout`, `ip`, `mac`, `mid`, `network_connection_initiated`, `network_protocol`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `process_version`, `report_ip`, `src_host_name`, `src_ip_addr`, `src_is_ipv6`, `src_port`, `timestamp`, `type`, `uuid` |
| `edr_mail_attachment_trans` | `asset_id`, `asset_oid`, `attachment`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `from`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `subject`, `timestamp`, `to`, `type`, `uuid` |
| `edr_mail_audit` | `addressee_urls`, `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_mac`, `client_report_ip`, `create_time`, `enclosure_detail`, `enclosure_name`, `ip`, `mail_title`, `message_body`, `process_name`, `report_ip`, `report_time`, `send_copy`, `sender_urls`, `syslog_topic` |
| `edr_memory_shield_log` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `event_date_creation`, `event_type`, `injected_dll`, `ip`, `mac`, `mid`, `module_file_path`, `process_call_trace`, `process_command_line`, `process_files_chain`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `target_process_command_line`, `target_process_id`, `target_process_md5`, `target_process_name`, `target_process_path`, `target_process_sign`, `type` |
| `edr_mobile_storage_client_log` | `activation`, `admin_name`, `asset_id`, `asset_oid`, `auth_node_id`, `capacity`, `client_activation`, `client_computer_working_group`, `client_core_number`, `client_create_time`, `client_domain`, `client_id`, `client_ie_version`, `client_info`, `client_ip`, `client_login_account`, `client_mac`, `client_memory_size`, `client_mid`, `client_name`, `client_nic_list`, `client_os`, `client_os_bit`, `client_os_version_build_version`, `client_os_version_describe`, `client_os_version_main`, `client_os_version_release_id`, `client_report_ip`, `client_report_ipv6`, `client_state`, `client_sys_space`, `client_system_language`, `client_tos_arch`, `client_tos_dist`, `client_tos_os`, `client_tos_version`, `client_type`, `client_update_time`, `computer_working_group`, `core_number`, `create_time`, `destination`, `detail`, `device_id`, `domain`, `eid`, `f`, `group_info`, `group_node_id`, `group_node_name`, `group_node_path`, `group_node_type`, `group_oid`, `group_tree_id`, `ie_version`, `ip`, `is_intranet`, `is_register`, `is_roam`, `label_name`, `last_time`, `log_report_type`, `login_account`, `login_user`, `mac`, `memory_size`, `mid`, `name`, `nic_list`, `node_id`, `node_name`, `node_type`, `number`, `oid`, `operation_time`, `os`, `os_bit`, `out_permission`, `out_valid_day`, `out_valid_max_times`, `path_level1`, `path_level10`, `path_level2`, `path_level3`, `path_level4`, `path_level5`, `path_level6`, `path_level7`, `path_level8`, `path_level9`, `pid`, `report_ip`, `report_ipv6`, `result`, `search_id`, `server_id`, `source`, `src_log_type`, `state`, `supplier`, `sys_space`, `syslog_topic`, `system_language`, `tree_id`, `update_time`, `usb_status`, `usb_type`, `user_create_time`, `user_email`, `user_group_info`, `user_group_names`, `user_id`, `user_info`, `user_mobile_phone_country_code`, `user_mobile_phone_number`, `user_name`, `user_number`, `user_real_name`, `user_source_factor`, `user_source_factor_id`, `user_source_factor_name`, `user_state`, `user_third_id`, `user_update_time`, `vid` |
| `edr_mobile_storage_web_log` | `a`, `admin_name`, `asset_id`, `asset_oid`, `capacity`, `create_time`, `device_id`, `eid`, `is_roam`, `label_name`, `log_report_type`, `name`, `number`, `out_permission`, `out_valid_day`, `pid`, `register_node_id`, `register_node_name`, `register_node_path`, `result`, `server_id`, `syslog_topic`, `usb_status`, `usb_type`, `user_name`, `user_number`, `vid` |
| `edr_name_pipe_event` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `gid`, `group_name`, `ip`, `mac`, `mid`, `pipe_name`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_net_out_log` | `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_create_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `last_time`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_patch_info` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_ip`, `client_report_ip`, `cloud_patch_status`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_result`, `event_type`, `ie_version`, `ip`, `login_account`, `mac`, `main`, `memory_size`, `mid`, `name`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `patch_all_num`, `patch_cnnid`, `patch_cnurl`, `patch_current_version`, `patch_cveid`, `patch_description`, `patch_exist_num`, `patch_info`, `patch_initial_version`, `patch_issues`, `patch_level`, `patch_name`, `patch_os_type`, `patch_patch_type`, `patch_path_file_details`, `patch_publish_date`, `patch_restart`, `patch_superseded`, `patch_supersedes`, `reason`, `release_id`, `report_ip`, `report_ipv6`, `search_id`, `state`, `sys_space`, `syslog_topic`, `system_language`, `tree_id`, `update_time` |
| `edr_penetration_event` | `all_share_path`, `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `device_type`, `event_date_creation`, `event_type`, `execute_method_name`, `execute_method_type`, `executed_command_line`, `executed_command_type`, `file_md5`, `file_path`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `registry_key_path`, `registry_value_details`, `registry_value_details_new`, `registry_value_name`, `registry_value_type`, `report_ip`, `service_name`, `service_path`, `source_process_command_line`, `source_process_guid`, `source_process_id`, `source_process_md5`, `source_process_name`, `source_process_path`, `src_ip_addr`, `src_ip_host`, `target_process_command_line`, `target_process_md5`, `target_process_name`, `target_process_path`, `target_process_sign`, `task_command`, `task_create_time`, `task_flag`, `task_name`, `task_next_time`, `task_sign`, `timestamp`, `type`, `wmi_filter_wql`, `wmi_wql_extend` |
| `edr_powershell_cmd_exec` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_report_ip`, `computer_name`, `create_time`, `custom_group_paths`, `env_version`, `event_date_creation`, `event_id`, `event_type`, `gid`, `group_name`, `hostname`, `ip`, `keywords`, `logger`, `mac`, `mid`, `payload`, `pid`, `powershell_create_time`, `powershell_payload`, `process_guid`, `process_id`, `process_internal_name`, `process_sign`, `process_user`, `report_ip`, `script_command`, `script_id`, `security_id`, `sub_task_id`, `task_id`, `thread_id`, `timestamp`, `type`, `user_data`, `uuid` |
| `edr_print_audit` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_mac`, `client_report_ip`, `create_time`, `event_detail`, `file_size`, `ip`, `print_title`, `process_name`, `report_ip`, `report_time`, `syslog_topic` |
| `edr_process_event` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_report_ip`, `computer_name`, `create_time`, `custom_group_paths`, `env_version`, `event_date_creation`, `event_type`, `gid`, `group_name`, `hostname`, `ip`, `logger`, `mac`, `mid`, `payload`, `pid`, `process_command_line`, `process_company`, `process_copyright`, `process_create_time`, `process_current_directory`, `process_description`, `process_guid`, `process_id`, `process_integrity_level`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_guid`, `process_parent_id`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_pparent_command_line`, `process_pparent_name`, `process_pparent_path`, `process_product`, `process_root_guid`, `process_root_id`, `process_sha1`, `process_sign`, `process_terminate_time`, `process_user`, `process_version`, `report_ip`, `sub_task_id`, `task_id`, `timestamp`, `type`, `user_logon_id`, `user_session_id`, `uuid` |
| `edr_process_inject` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `gid`, `group_name`, `injected_dll`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `target_process_guid`, `target_process_id`, `target_process_md5`, `target_process_path`, `target_process_sign`, `timestamp`, `type`, `uuid` |
| `edr_process_log` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_create_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `mode`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `path`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_process_permission_info` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_call_trace`, `process_command_line`, `process_granted_access`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `target_process_guid`, `target_process_id`, `target_process_path`, `thread_id`, `timestamp`, `type`, `uuid` |
| `edr_reg_change` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `registry_key_path`, `registry_key_path_renamed`, `registry_value_details`, `registry_value_details_new`, `registry_value_name`, `registry_value_type`, `report_ip`, `timestamp`, `type`, `uuid` |
| `edr_remote_assistance_file_transfer` | `action`, `activation`, `admin_name`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_name`, `file_path`, `file_size`, `file_transfer_direction`, `file_transfer_result`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `params_id`, `release_id`, `remote_initiator`, `report_ip`, `report_ipv6`, `report_time`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_remote_assistance_log` | `action`, `activation`, `admin_name`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `params_id`, `release_id`, `remote_initiator`, `remote_reason`, `remote_result`, `remote_time`, `report_ip`, `report_ipv6`, `report_time`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `terminal_confirm`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_ssid_log` | `action`, `activation`, `build_version`, `client_id`, `client_mac`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `report_time`, `result`, `scanners`, `sha1`, `ssid_log_type`, `state`, `sys_space`, `system_language`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_system_account_audit` | `account_name`, `account_type`, `action`, `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_mac`, `client_report_ip`, `create_time`, `ip`, `report_ip`, `report_time`, `syslog_topic` |
| `edr_system_protection` | `activation`, `asset_id`, `asset_oid`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `tree_id`, `trigger_mode`, `update_time`, `virus_name`, `virus_type` |
| `edr_usb_file_trans` | `asset_id`, `asset_oid`, `client_id`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `file_md5`, `file_path`, `file_path_new`, `gid`, `group_name`, `ip`, `mac`, `mid`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `timestamp`, `type`, `usb_sn`, `usb_sn_new`, `uuid` |
| `edr_webpage_protection` | `activation`, `build_version`, `client_id`, `computer_working_group`, `core_number`, `create_time`, `describe`, `domain`, `event_time`, `file_alarm_time`, `file_create_time`, `file_path`, `guid`, `ie_version`, `login_account`, `mac`, `main`, `md5`, `memory_size`, `mid`, `name`, `need_reboot`, `nic_list`, `node_id`, `node_name`, `node_type`, `oid`, `os`, `os_bit`, `release_id`, `report_ip`, `report_ipv6`, `result`, `scanners`, `sha1`, `state`, `sys_space`, `system_language`, `tree_id`, `trigger_mode`, `update_time`, `virus_name`, `virus_type`, `visit_ip` |
| `edr_website_audit` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_mac`, `client_report_ip`, `create_time`, `ip`, `process_name`, `report_ip`, `report_time`, `syslog_topic`, `target_url`, `website_title` |
| `edr_wmi_event` | `asset_id`, `asset_oid`, `client_id`, `client_ip`, `client_report_ip`, `computer_name`, `custom_group_paths`, `event_date_creation`, `event_type`, `gid`, `group_name`, `ip`, `mac`, `mid`, `payload`, `process_command_line`, `process_guid`, `process_id`, `process_internal_name`, `process_md5`, `process_name`, `process_original_name`, `process_parent_command_line`, `process_parent_internal_name`, `process_parent_name`, `process_parent_original_name`, `process_parent_path`, `process_parent_sign`, `process_path`, `process_sha1`, `process_sign`, `process_user`, `report_ip`, `sub_task_id`, `task_id`, `timestamp`, `type`, `uuid`, `wmi_consumer_destination`, `wmi_consumer_name`, `wmi_consumer_type`, `wmi_filter_name`, `wmi_filter_wql`, `wmi_namespace`, `wmi_operation` |
| `ignore` | （无命名捕获） |
| `ignore_other` | （无命名捕获） |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 29 |  |
| 2 | `OK` | 31 |  |
| 3 | `OK` | 39 |  |
| 4 | `OK` | 31 |  |
| 5 | `OK` | 36 |  |
| 6 | `OK` | 36 |  |
| 7 | `OK` | 100 |  |
| 8 | `OK` | 88 |  |
| 9 | `OK` | 87 |  |
| 10 | `OK` | 89 |  |
| 11 | `OK` | 83 |  |
| 12 | `OK` | 92 |  |
| 13 | `OK` | 127 |  |
| 14 | `OK` | 171 |  |
| 15 | `OK` | 90 |  |
| 16 | `OK` | 83 |  |
| 17 | `OK` | 81 |  |
| 18 | `OK` | 84 |  |
| 19 | `OK` | 86 |  |
| 20 | `OK` | 103 |  |
| 21 | `OK` | 103 |  |
| 22 | `OK` | 55 |  |
| 23 | `OK` | 13 |  |
| 24 | `OK` | 91 |  |
| 25 | `OK` | 122 |  |
| 26 | `OK` | 122 |  |
| 27 | `OK` | 87 |  |
| 28 | `OK` | 85 |  |
| 29 | `OK` | 82 |  |
| 30 | `OK` | 85 |  |
| 31 | `OK` | 93 |  |
| 32 | `OK` | 153 |  |
| 33 | `OK` | 174 |  |
| 34 | `OK` | 96 |  |
| 35 | `OK` | 87 |  |
| 36 | `OK` | 93 |  |
| 37 | `OK` | 92 |  |
| 38 | `OK` | 105 |  |
| 39 | `OK` | 14 |  |
| 40 | `OK` | 54 |  |
| 41 | `OK` | 40 |  |
| 42 | `OK` | 46 |  |
| 43 | `OK` | 47 |  |
| 44 | `OK` | 43 |  |
| 45 | `OK` | 41 |  |
| 46 | `OK` | 55 |  |
| 47 | `OK` | 55 |  |
| 48 | `OK` | 51 |  |
| 49 | `OK` | 51 |  |
| 50 | `OK` | 54 |  |
| 51 | `OK` | 54 |  |
| 52 | `OK` | 45 |  |
| 53 | `OK` | 45 |  |
| 54 | `OK` | 2 |  |
| 55 | `OK` | 228 |  |
| 56 | `OK` | 131 |  |
| 57 | `OK` | 45 |  |
