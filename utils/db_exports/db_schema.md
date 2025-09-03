# Database Documentation: db_horarios_dev


## Table: `Sheet1`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | YES |  | None |  |  |
| n_codper | int | YES |  | None |  |  |
| c_codmod | int | YES |  | None |  |  |
| c_codesp | varchar(255) | YES |  | None |  |  |
| n_ciclo | int | YES |  | None |  |  |
| c_codcur | varchar(255) | YES |  | None |  |  |
| c_alu | varchar(255) | YES |  | None |  |  |
| c_grpcur | varchar(255) | YES |  | None |  |  |
| turno_id | int | YES |  | None |  |  |

## Table: `_prisma_migrations`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | varchar(36) | NO | PRI | None |  |  |
| checksum | varchar(64) | NO |  | None |  |  |
| finished_at | datetime(3) | YES |  | None |  |  |
| migration_name | varchar(255) | NO |  | None |  |  |
| logs | text | YES |  | None |  |  |
| rolled_back_at | datetime(3) | YES |  | None |  |  |
| started_at | datetime(3) | NO |  | CURRENT_TIMESTAMP(3) | DEFAULT_GENERATED |  |
| applied_steps_count | int unsigned | NO |  | 0 |  |  |

## Table: `asistencia`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| docente_id | int | NO | MUL | None |  |  |
| aula_id | int | NO | MUL | None |  |  |
| fecha | datetime(3) | NO |  | None |  |  |
| dia | varchar(191) | NO |  | None |  |  |
| hora | datetime(3) | NO |  | None |  |  |
| tipo | enum('entrada','salida') | NO |  | None |  |  |
| salida_id | int | YES | MUL | None |  |  |

**Foreign Keys:**
- `aula_id` → `aula.id`
- `docente_id` → `docente.id`
- `salida_id` → `asistencia.id`

## Table: `aula`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| c_codaula | varchar(191) | NO |  | None |  |  |
| n_piso | int | NO |  | None |  |  |
| pabellon | varchar(191) | NO |  | None |  |  |
| n_capacidad | varchar(191) | NO |  | None |  |  |
| c_obs | text | YES |  | None |  |  |
| ip | varchar(191) | YES |  | None |  |  |
| id_aula_sigu | varchar(191) | YES |  | None |  |  |

## Table: `curso`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| n_codper | varchar(191) | NO |  | None |  |  |
| c_codmod | int | NO |  | None |  |  |
| c_codfac | varchar(191) | NO |  | None |  |  |
| nom_fac | varchar(191) | NO |  | None |  |  |
| c_codesp | varchar(191) | NO |  | None |  |  |
| nomesp | varchar(191) | NO |  | None |  |  |
| c_codcur | varchar(191) | NO |  | None |  |  |
| c_nomcur | varchar(191) | NO |  | None |  |  |
| n_ciclo | int | NO |  | None |  |  |
| c_area | varchar(191) | NO |  | None |  |  |
| n_codper_equ | varchar(191) | YES |  | None |  |  |
| c_codmod_equ | int | YES |  | None |  |  |
| c_codfac_equ | varchar(191) | YES |  | None |  |  |
| c_codesp_equ | varchar(191) | YES |  | None |  |  |
| c_codcur_equ | varchar(191) | YES |  | None |  |  |
| c_nomcur_equ | varchar(191) | YES |  | None |  |  |
| turno_id | int | NO | MUL | None |  |  |
| c_alu | int | YES |  | None |  |  |

**Foreign Keys:**
- `turno_id` → `turno.id`

## Table: `departamento`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| nombre | varchar(191) | NO |  | None |  |  |

## Table: `distrito`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| nombre | varchar(191) | NO |  | None |  |  |
| provincia_id | int | NO | MUL | None |  |  |

**Foreign Keys:**
- `provincia_id` → `provincia.id`

## Table: `docente`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| c_codfac | varchar(191) | NO |  | None |  |  |
| nom_fac | varchar(191) | NO |  | None |  |  |
| c_nomdoc | varchar(191) | NO |  | None |  |  |
| h_min | int | NO |  | None |  |  |
| h_max | int | NO |  | None |  |  |
| tipo | int | NO |  | None |  |  |
| h_total | double | NO |  | 0 |  |  |
| c_dnidoc | char(8) | NO | UNI | None |  |  |
| h_rectorado | int | NO |  | None |  |  |
| v1 | int | NO |  | None |  |  |
| v2 | int | NO |  | None |  |  |
| id_funcion | int | YES | MUL | None |  |  |

**Foreign Keys:**
- `id_funcion` → `funcion_docente.id`

## Table: `funcion_docente`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None |  |  |
| descripcion | varchar(50) | YES |  | None |  |  |

## Table: `grupo_sincro`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| curso_id | int | NO | MUL | None |  |  |
| padre_curso_id | int | NO | MUL | None |  |  |
| tipo | int | NO |  | None |  |  |
| shortname | varchar(191) | NO |  | None |  |  |

**Foreign Keys:**
- `curso_id` → `curso.id`
- `padre_curso_id` → `curso.id`

## Table: `horario`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| dia | varchar(191) | YES |  | None |  |  |
| h_inicio | datetime(3) | YES |  | None |  |  |
| h_fin | datetime(3) | YES |  | None |  |  |
| n_horas | double | NO |  | None |  |  |
| c_color | varchar(191) | YES |  | None |  |  |
| tipo | varchar(191) | NO |  | None |  |  |
| h_umaPlus | double | YES |  | None |  |  |
| aula_id | int | YES | MUL | None |  |  |
| docente_id | int | YES | MUL | None |  |  |
| curso_id | int | NO | MUL | None |  |  |
| turno_id | int | NO | MUL | None |  |  |
| modalidad | varchar(191) | NO |  | None |  |  |

**Foreign Keys:**
- `aula_id` → `aula.id`
- `curso_id` → `curso.id`
- `docente_id` → `docente.id`
- `turno_id` → `turno.id`

## Table: `item`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| modulo_id | int | NO | MUL | None |  |  |
| nombre | varchar(255) | NO |  | None |  |  |
| codigo | varchar(255) | NO | UNI | None |  |  |
| createdAt | timestamp | YES |  | None |  |  |
| updatedAt | timestamp | YES |  | None |  |  |

**Foreign Keys:**
- `modulo_id` → `modulo.id`

## Table: `log`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| user_id | int | YES | MUL | None |  |  |
| entidad | varchar(100) | NO |  | None |  |  |
| accion | varchar(50) | NO |  | None |  |  |
| descripcion | text | YES |  | None |  |  |
| before | json | YES |  | None |  |  |
| after | json | YES |  | None |  |  |
| ip | varchar(45) | YES |  | None |  |  |
| createdAt | datetime(3) | NO |  | CURRENT_TIMESTAMP(3) | DEFAULT_GENERATED |  |

**Foreign Keys:**
- `user_id` → `user.id`

## Table: `modulo`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| nombre | varchar(255) | NO |  | None |  |  |
| codigo | varchar(255) | NO | UNI | None |  |  |
| icono | text | YES |  | None |  |  |
| estado | char(1) | NO |  | A |  |  |
| createdAt | timestamp | YES |  | None |  |  |
| updatedAt | timestamp | YES |  | None |  |  |

## Table: `periodo`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| n_codper | int | NO | PRI | None |  |  |
| f_cierre | datetime(3) | NO |  | None |  |  |

## Table: `permission`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| user_id | int | NO | MUL | None |  |  |
| item_id | int | NO | MUL | None |  |  |
| estado | char(1) | NO |  | A |  |  |
| createdAt | timestamp | YES |  | None |  |  |
| updatedAt | timestamp | YES |  | None |  |  |

**Foreign Keys:**
- `item_id` → `item.id`
- `user_id` → `user.id`

## Table: `provincia`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| nombre | varchar(191) | NO |  | None |  |  |
| departamento_id | int | NO | MUL | None |  |  |

**Foreign Keys:**
- `departamento_id` → `departamento.id`

## Table: `turno`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| n_codper | int | NO | MUL | None |  |  |
| n_codpla | int | NO |  | None |  |  |
| c_codfac | varchar(191) | NO |  | None |  |  |
| nom_fac | varchar(191) | NO |  | None |  |  |
| c_codesp | varchar(191) | NO |  | None |  |  |
| nomesp | varchar(191) | NO |  | None |  |  |
| c_grpcur | varchar(191) | NO |  | None |  |  |
| c_codmod | int | NO |  | None |  |  |
| c_nommod | varchar(191) | NO |  | None |  |  |
| n_ciclo | int | NO |  | None |  |  |
| estado | int | NO |  | 0 |  |  |
| subido_sigu | tinyint(1) | NO |  | 0 |  |  |

**Foreign Keys:**
- `n_codper` → `periodo.n_codper`

## Table: `user`

| Column | Type | Null | Key | Default | Extra | Comment |
|--------|------|------|-----|---------|-------|---------|
| id | int | NO | PRI | None | auto_increment |  |
| nombre | varchar(191) | YES |  | None |  |  |
| apellido | varchar(191) | YES |  | None |  |  |
| genero | varchar(191) | YES |  | None |  |  |
| grado | varchar(191) | YES |  | None |  |  |
| estado | char(1) | NO |  | A |  |  |
| email | varchar(191) | NO | UNI | None |  |  |
| password | varchar(191) | YES |  | None |  |  |
| googleId | varchar(191) | YES | UNI | None |  |  |
| microsoftId | varchar(191) | YES | UNI | None |  |  |
| authProvider | enum('LOCAL','GOOGLE','MICROSOFT') | NO |  | LOCAL |  |  |
| createdAt | datetime(3) | NO |  | CURRENT_TIMESTAMP(3) | DEFAULT_GENERATED |  |
| updatedAt | datetime(3) | NO |  | None |  |  |