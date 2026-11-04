# WPL 解析字段汇总：`jhpt_api_access_log`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/jhpt_api_access_log/parse.wpl`
- 样本：`data/in_dat/jhpt_api_access_log/gen.dat`
- 样本 SHA-256：`2433f2301e6bdeea8a7c3567c94a2eb48ed146441d04fae589eb486063922901`（用于保证重复生成结果可复核）
- 输入：1 条；逐条解析成功：1；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `access_key` | `chars` | 1 | mock_access_key_20260428165900_07 | 是 |
| `access_pwd` | `chars` | 1 | mock_access_pwd_20260428165900_07 | 是 |
| `api_id` | `chars` | 1 | api_mock_00001007 | 是 |
| `api_name` | `chars` | 1 | 法人基础信息 | 是 |
| `api_name_z` | `chars` | 1 | 法人基础信息 | 是 |
| `api_source_org_code` | `chars` | 1 | a1a96efd-4b35-4a79-bbf3-a3ab2c60c85e | 是 |
| `api_source_org_id` | `chars` | 1 | 18f66f2a73b741f1ba7da3cf28b15384 | 是 |
| `api_source_org_name` | `chars` | 1 | 区大数据中心 | 是 |
| `api_source_user_id` | `chars` | 1 |  | 是 |
| `api_source_user_name` | `chars` | 1 |  | 是 |
| `application_org` | `chars` | 1 | 区市场监管局 | 是 |
| `application_org_code` | `chars` | 1 | app_org_code_mock_003 | 是 |
| `application_org_id` | `chars` | 1 | app_org_id_mock_003 | 是 |
| `application_table` | `chars` | 1 |  | 是 |
| `application_table_id` | `chars` | 1 |  | 是 |
| `application_time` | `chars` | 1 | Wed Sep 2 16:59:00 CST 2026 | 是 |
| `application_user_id` | `chars` | 1 | app_user_mock_0007 | 是 |
| `application_username` | `chars` | 1 | 王五 | 是 |
| `cmpl_req_time` | `chars` | 1 | 2026-09-02T16:59:08 | 是 |
| `created_at` | `chars` | 1 | 2026-09-02T16:59:10 | 是 |
| `deal_id` | `chars` | 1 | deal_mock_0007 | 是 |
| `deal_name` | `chars` | 1 | 王五 | 是 |
| `deal_time` | `chars` | 1 | Tue Apr 28 | 是 |
| `dstr_cd` | `chars` | 1 | 310112 | 是 |
| `dstr_nme` | `chars` | 1 | 闵行区 | 是 |
| `jhpt_delete` | `digit` | 1 | 0 | 是 |
| `jhpt_update_time` | `chars` | 1 | 2026-09-02T16:59:09 | 是 |
| `log_desc` | `chars` | 1 | 大数据资源平台日志 | 是 |
| `log_id` | `chars` | 1 | mock-7d-20260428110332895-07 | 是 |
| `log_time` | `chars` | 1 | 2026-09-02T16:59:10 | 是 |
| `log_type` | `chars` | 1 | jhpt_api_access_log | 是 |
| `log_type_indx` | `digit` | 1 | 5 | 是 |
| `ot_org_z` | `chars` | 1 | 区大数据中心 | 是 |
| `raw_msg` | `chars` | 1 | {\"api_id\": \"api_mock_00001007\", \"log_id\": \"mock-7d-20260428110332895-07\", \"deal_id\": \"deal_mock_0007\", \"dstr_cd\": \"310112\", \"req_nme\": \"市场监管业务系统\", \"api_name\"… | 是 |
| `req_data` | `chars` | 1 | table=mock_exchange_table; params={task_id=20260428165900, page_no=2, page_size=20} | 是 |
| `req_data_ext` | `chars` | 1 | application/json;charset=UTF-8 | 是 |
| `req_ipadr` | `chars` | 1 | 32.1.10.187 | 是 |
| `req_nme` | `chars` | 1 | 市场监管业务系统 | 是 |
| `resp_ipadr` | `chars` | 1 | 32.101.71.117 | 是 |
| `resp_nme` | `chars` | 1 | 共享交换平台 | 是 |
| `resv_info` | `chars` | 1 | 签名校验失败 | 是 |
| `rqmt_nbr` | `chars` | 1 | XQ0310112003600007 | 是 |
| `rslt_cnt` | `digit` | 1 | 8 | 是 |
| `rslt_datas` | `digit` | 1 | 7 | 是 |
| `rslt_indx` | `digit` | 1 | 1 | 是 |
| `strt_req_time` | `chars` | 1 | 2026-09-02T16:59:00 | 是 |
| `sys_id_z` | `chars` | 1 | sys-mock-008 | 是 |
| `sys_name_z` | `chars` | 1 | 市场监管业务系统 | 是 |
| `table_orgname` | `chars` | 1 | 区市场监管局 | 是 |
| `table_sysname` | `chars` | 1 | 市场监管业务系统 | 是 |
| `updated_at` | `chars` | 1 | 2026-09-02T16:59:10 | 是 |
| `user_nme` | `chars` | 1 | wangwu | 是 |
| `warp_parse_table` | `chars` | 1 | tbl_log_data_usage_org | 是 |
| `wp_source_type` | `chars` | 1 | postgres | 否 |
| `wp_src_key` | `chars` | 1 | postgres_jhpt_api_access_log | 否 |
| `wp_src_val` | `chars` | 1 | postgres | 否 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `jhpt_api_access_log` | （无命名捕获） |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 56 |  |
