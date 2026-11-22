-- ============================================================
-- MIGRACIÓN SPRINT 2 — Acceso por roles y registro de unidades
-- Centro Empresarial Paralelo 108
-- Ejecutar DESPUÉS de paralelo108_energia.sql y sprint1_migracion.sql
-- (en phpMyAdmin: pestaña SQL). Se puede ejecutar varias veces.
-- ============================================================

USE paralelo108_energia;

-- ------------------------------------------------------------
-- T-02: los usuarios de prueba tenían textos que no eran hashes bcrypt
-- reales ('$2b$12$hashAdmin001'). Se reemplazan por hashes válidos.
-- Contraseñas de PRUEBA (solo para el entorno local, ver README):
--   ADMINISTRADOR -> Admin108*
--   OPERADOR      -> Oper108*
--   AUDITOR       -> Audi108*
-- ------------------------------------------------------------
UPDATE usuario
SET contrasenia_hash = '$2b$12$tys0ro.UHGQ6la/bhDuMaeXiIZr.dqKVLtsKJPecTx/Y9vmgdNCGy'
WHERE rol = 'ADMINISTRADOR';

UPDATE usuario
SET contrasenia_hash = '$2b$12$UjFnznYyqCwN0gGIcFlv2OGeKGd8O2ogiSh2599xBSfR..SbP8u1m'
WHERE rol = 'OPERADOR';

UPDATE usuario
SET contrasenia_hash = '$2b$12$aTX6Rn3FacE9Q8SBzM9tkOLwrqFOYtZ0BG79dK4U5riT/ECoCkAl6'
WHERE rol = 'AUDITOR';
