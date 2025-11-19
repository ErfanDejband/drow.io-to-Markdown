## MU_AUDIT_LOG
### audit_logs
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| table_name | str[indexed] | |
| record_id | [uuid] | |
| action_type | str[enum] | |
| msg_correlation_id | [uuid][indexed] | |
| operated_by_user_entity_id | str | FK |
| action_performed_at | [datetime_UTC] | |
| created_at | [datetime_UTC] | |

### audit_changes
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| field_changed | str | |
| old_value | str | |
| new_value | str | |
| fk_audit_log_id | [uuid][indexed] | FK |

---
## MU_USER_PROFILE
### TBD
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| EMAIL | str[nullable][indexed] | |
| EMAIL_CONSTRAINT | str[nullable] | [unique] (composite with REALM_ID) |
| EMAIL_VERIFIED | [bool] | |
| ENABLED | [bool] | |
| FEDERATION_LINK | str[nullable] | |
| FIRST_NAME | str[nullable] | |
| LAST_NAME | str[nullable] | |
| USERNAME | str[nullable] | [unique] (composite with REALM_ID) |
| CREATED_TIMESTAMP | [bigint][nullable] | |
| SERVICE_ACCOUNT_CLIENT_LINK | str[nullable][indexed] | |
| NOT_BEFORE | [bool] | |
| REALM_ID | str[nullable][indexed] | FK |

---
## MU_MANUFACTURING_ORDER
### manufacturing_orders
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| manufacturing_order_number | str | [unique] |
| quantity | [int] | |
| current_status | str[enum][indexed] | name=manufacturing_order_status_enum |
| notes | [str] | |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| fk_production_line_id | [uuid][indexed] | FK |
| fk_part_id | [uuid][indexed] | FK |
| due_date | [datetime_UTC][indexed] | |
| started_at | [datetime_UTC][nullable][indexed] | |
| completed_at | [datetime_UTC][nullable][indexed] | |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### manufacturing_order_status
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| old_status | str[nullable][indexed] | |
| new_status | str[indexed] | |
| notes | [str] | |
| fk_manufacturing_order_id | [uuid][indexed] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC] | |

---
## MU_MATERIAL
### materials
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| batch_number | str[indexed] | compound unique with identifier |
| quantity | [int] | |
| received_at | [datetime_UTC] | |
| material_name | str | |
| material_identifier | str[nullable][unique] | |
| available_quantity | [int] | |
| fk_part_id | [uuid] | FK |
| fk_material_type_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### material_consumption_records
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| quantity | [int] | |
| usage_take_or_return | [Enum] | |
| notes | [str] | |
| fk_material_id | [uuid] | FK |
| fk_manufacturing_order_id | [uuid][indexed] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| is_deleted | [bool][indexed] | |

### material_typesrs
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| material_type | str | [unique] |
| created_at | [datetime_UTC][indexed] | |

---
## MU_PRODUCTION_LINE
### production_countries
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| country_name | str | |
| country_label | str[1] | uniqe if is_deleted=0 |
| notes | [str] | |
| is_published | [bool][indexed] | |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### production_sites
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| site_name | str | |
| site_label | str[1] | uniqe if is_deleted=0 |
| notes | [str] | |
| is_published | [bool][indexed] | |
| fk_production_country_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### production_lines
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| line_name | str | |
| line_label | str[1] | uniqe if is_deleted=0 |
| notes | [str] | |
| is_published | [bool][indexed] | |
| fk_production_site_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

---
## MU_OPERATION
### operations
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| operation_number | str | unique, fk_production_line_id |
| operation_name | str[indexed] | |
| notes | [str] | |
| fk_production_line_id | [uuid][indexed] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### operation_workstations
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| operation_workstation_name | str[indexed] | |
| operation_workstation_description | str[nullable] | |
| fk_operation_id | [uuid] | FK |
| fk_operation_workstation_type_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### operation_workstation_input_parts
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| quantity | [int] | |
| fk_part_id | [uuid] | FK |
| fk_operation_workstation_id | [uuid] | FK |
| fk_operation_id | [uuid] | FK |
| sequence | [int] | unique/fk_operation_id |
| fk_produced_part_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### operation_workstation_types
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| operation_workstation_name | str | |
| notes | [str] | |
| color | str | |
| is_deleted | [bool] | |

### operation_workstation_serialization_rules
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_parent_part_id | [uuid][indexed] | FK |
| fk_child_part_id | [uuid][indexed] | FK |
| fk_operation_id | [uuid][indexed] | FK |
| fk_operation_workstation_id | [uuid][indexed] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| is_deleted | [bool] | |

---
## MU_WORK_ORDER
### work_orders
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| work_order_number | str | [unique] |
| quantity | [int] | |
| current_status | [Enum] | name=Work_order_status_enum |
| notes | [str] | |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| fk_manufacturing_order_id | [uuid][indexed] | FK |
| fk_part_id | [uuid][indexed] | FK |
| fk_operation_id | [uuid][indexed] | FK |
| due_date | [datetime_UTC] | |
| started_at | [datetime_UTC][nullable][indexed] | |
| completed_at | [datetime_UTC][nullable][indexed] | |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC] | |
| is_deleted | [bool][indexed] | |

### work_order_status
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| old_status | str[nullable][indexed] | |
| new_status | str[indexed] | |
| notes | [str] | |
| fk_work_order_id | [uuid][indexed] | FK |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC] | |

---
## MU_PART
### parts
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| part_number | str[unique][indexed] | |
| part_name | str[indexed] | |
| is_key_part | [bool][indexed] | |
| identifier_type | [enum] | |
| part_type | [enum][indexed] | |
| notes | [str] | |
| fk_created_by_user_entity_id | [uuid][indexed] | FK |
| created_at | [datetime_UTC][indexed] | |
| updated_at | [datetime_UTC][indexed] | |
| is_deleted | [bool][indexed] | |

---
## MU_SERIALIZATION
### serializations
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_parent_material_id | [uuid] | FK |
| fk_child_material_id | [uuid] | FK |
| fk_operation_workstation_id | [uuid] | FK |
| fk_created_by_user_entity_id | [uuid] | FK |
| created_at | [datetime_UTC] | |
| is_deleted | [bool] | |

---
## MU_ROUTE_RECORD
### route_records
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| test_data | str[JSON][nullable] | |
| error_code | str[indexed] | |
| test_software_identifier | varchar[MAX] | |
| equipment_identifier | varchar[MAX] | |
| fk_operation_workstation_id | [uuid] | FK |
| fk_operator_user_entity_id | [uuid][indexed] | FK |
| fk_material_id | [uuid] | FK |
| fk_work_order_id | [uuid] | FK |
| action_started_at | [datetime_UTC] | |
| action_ended_at | [datetime_UTC] | |
| created_at | [datetime_UTC][indexed] | |
| is_deleted | [bool][indexed] | |

---
## MU_ROUTE_RECORD_AGGREGATOR
### route_record_aggregator
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_material_id | [uuid] | |
| material_identifier | varchar[128] | |
| material_batch_number | varchar[128] | |
| material_name | varchar[128] | |
| fk_operation_workstation_id | [uniqueidentifier] | |
| operation_workstation_type | varchar[256] | |
| fk_route_record_id | [uniqueidentifier] | |
| route_record_created_by_user_entity_id | [uniqueidentifier] | |
| route_record_result | varchar[6] | |
| route_record_created_at | [datetime] | |
| fk_work_order_id | [uuid] | |
| work_order_number | varchar[256] | |
| work_order_started_at | [datetime_UTC] | |
| work_order_completed_at | [datetime_UTC] | |
| work_order_created_by_user_entity_id | [uniqueidentifier] | |
| created_at | [datetime] | |
| is_deleted | [bit] | |
| equipment_identifier | varchar[max] | |
| test_software_identifier | varchar[max] | |

---
## MU_SERIALIZATION_AGGREGATOR
### serialization_aggregator
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_parent_material_id | [uuid] | |
| parent_material_identifier | [nvarchar(50)] | |
| parent_material_type_name | [nvarchar(128)] | |
| fk_child_material_id | [uuid] | |
| child_material_identifier | [nvarchar(50)] | |
| child_material_type_name | [nvarchar(128)] | |
| fk_operation_workstation_id | [uuid] | |
| operation_workstation_name | [nvarchar(10)] | |
| operation_workstation_type | [nvarchar(256)] | |
| fk_work_order_id | [uuid] | |
| work_order_number | [nvarchar(256)] | |
| serialization_created_at | [datetime_UTC] | |
| fk_parent_part_id | [uuid] | |
| parent_part_name | [nvarchar(50)] | |
| parent_part_number | [nvarchar(50)] | |
| fk_child_part_id | [uuid] | |
| child_part_name | [nvarchar(50)] | |
| child_part_number | [nvarchar(50)] | |
| created_at | [datetime] | |
| is_deleted | [bit] | |

---
## MU_REPORT_AGGREGATOR
### production_summaries
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_manufacturing_order_id | [uuid, nullable] | |
| manufacturing_order_number | str[nullable] | |
| manufacturing_order_started_at | [datetime_UTC, nullable] | |
| fk_work_order_id | [uuid, nullable] | |
| work_order_number | str[nullable] | |
| work_order_target_quantity | [int, nullable] | |
| work_order_produced_quantity | [int, nullable] | |
| work_order_in_progress_quantity | [int, nullable] | |
| work_order_failed_quantity | [int, nullable] | |
| work_order_started_at | [datetime_UTC, nullable] | |
| work_order_completed_at | [datetime_UTC, nullable] | |
| fk_production_line_id | [uuid, nullable] | |
| production_line_name | str[nullable] | |
| production_line_label | str[nullable] | |
| fk_operation_id | [uuid, nullable] | |
| operation_name | str[nullable] | |
| fk_operation_workstation_id | [uuid, nullable] | |
| operation_workstation_name | str[nullable] | |
| fk_created_by_user_entity_id | [uuid, nullable] | |
| created_at | [datetime_UTC, nullable] | |
| is_deleted | [bool] | |

### route_records
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_production_summary_id | [uuid] | FK |
| test_data | str | |
| error_code | str | |
| fk_work_order_id | [uuid] | FK |
| fk_manufacturing_order_id | [uuid] | FK |
| fk_operation_workstation_id | [uuid] | FK |
| operation_workstation_name | str | |
| fk_part_id | [uuid] | FK |
| part_number | str | |
| part_name | str | |
| material_identifier | str | |
| fk_operator_user_entity_id | [uuid] | FK |
| operator_employee_id | str | |
| action_started_at | [datetime_UTC] | |
| action_ended_at | [datetime_UTC] | |
| created_at | [datetime_UTC] | |
| is_deleted | [bool] | |

---
## MU_MATERIAL_WORKSTATION_ROUTE_RECORD_SERIALIZATION_AGGREGATOR
### material_workstation_route_record_serialization_aggregator
| Column | Type | Constraints |
|--------|------|-------------|
| id | [uuid] | PK |
| fk_material_id | [uuid] | |
| fk_route_record_id | [uuid] | |
| fk_operation_workstation_id | [uuid] | |
| operation_workstation_name | [nvarchar(10)] | |
| operatoin_workstation_sequence | [int] | unique/fk_operation_id |
| fk_serialization_id | [uuid] | |