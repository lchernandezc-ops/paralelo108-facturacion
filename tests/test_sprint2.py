"""
Pruebas automáticas del Sprint 2 (T-06, T-09, T-10).

HU-05 Iniciar sesión según el rol
HU-06 Registrar las unidades privadas

Usan la misma base de pruebas que el Sprint 1 (se recrea en cada prueba).
Ejecutar desde la carpeta del proyecto:
    python -m unittest -v
"""

import time
import unittest
from datetime import timedelta
from decimal import Decimal

from tests.test_sprint1 import (BaseSprint, aplicacion, q, ejecutar, JUNIO, LECTURAS_JUNIO)

ADMIN = ("lhernandez@paralelo108.co", "Admin108*")
OPERADOR = ("mruiz@paralelo108.co", "Oper108*")
AUDITOR = ("storres@paralelo108.co", "Audi108*")


class BaseSprint2(BaseSprint):
    def setUp(self):
        super().setUp()
        self.c = aplicacion.app.test_client()  # cliente SIN sesión

    def ingresar(self, credenciales, follow=True):
        correo, clave = credenciales
        return self.c.post("/login", data={"correo": correo, "contrasenia": clave},
                           follow_redirects=follow)

    def nueva_unidad(self, **cambios):
        datos = {"codigo_unidad": "P108-501", "nombre_propietario": "Solar Andina S.A.S.",
                 "correo_electronico": "contacto@solarandina.co", "telefono": "3001234567",
                 "piso": "5", "coeficiente": "7.5", "numero_serie": "MED-ABB-01200",
                 "marca": "ABB", "tipo_medidor": "MANUAL", "fecha_instalacion": "2026-11-10"}
        datos.update(cambios)
        return self.c.post("/unidades/nueva", data=datos, follow_redirects=True)


class TestHU05InicioSesion(BaseSprint2):
    def test_c1_ingreso_valido_con_bcrypt(self):
        hash_bd = q("SELECT contrasenia_hash FROM usuario WHERE id_usuario = 1")[0]["contrasenia_hash"]
        self.assertTrue(hash_bd.startswith("$2b$12$"))
        r = self.ingresar(ADMIN)
        self.assertEqual(r.status_code, 200)
        self.assertIn("Bienvenido(a)", self.texto(r))
        self.assertIsNotNone(q("SELECT ultimo_acceso FROM usuario WHERE id_usuario = 1")[0]["ultimo_acceso"])

    def test_c2_datos_incorrectos_mismo_mensaje(self):
        r1 = self.ingresar((ADMIN[0], "clave-equivocada"))
        r2 = self.ingresar(("noexiste@paralelo108.co", "Admin108*"))
        for r in (r1, r2):
            self.assertEqual(r.status_code, 401)
            self.assertIn("Correo o contraseña incorrectos.", self.texto(r))
            self.assertNotIn("Bienvenido", self.texto(r))

    def test_c3_usuario_inactivo_no_ingresa(self):
        ejecutar("UPDATE usuario SET activo = FALSE WHERE correo = %s", (OPERADOR[0],))
        r = self.ingresar(OPERADOR)
        self.assertEqual(r.status_code, 401)
        self.assertIn("Correo o contraseña incorrectos.", self.texto(r))

    def test_c4_sin_sesion_redirige_al_ingreso(self):
        for ruta in ("/", "/unidades", "/lecturas", "/generacion", "/liquidacion", "/unidades/nueva"):
            r = self.c.get(ruta)
            self.assertEqual(r.status_code, 302, ruta)
            self.assertIn("/login", r.headers["Location"], ruta)
        r = self.c.post(f"/liquidar/{JUNIO}")
        self.assertEqual(r.status_code, 302)

    def test_c5_auditor_solo_consulta(self):
        self.ingresar(AUDITOR)
        for ruta in ("/", "/unidades", "/liquidacion"):
            self.assertEqual(self.c.get(ruta).status_code, 200, ruta)
        for ruta in ("/lecturas", "/generacion", "/unidades/nueva"):
            self.assertEqual(self.c.get(ruta).status_code, 403, ruta)
        self.assertEqual(self.c.post(f"/liquidar/{JUNIO}").status_code, 403)
        self.assertEqual(self.nueva_unidad().status_code, 403)

    def test_c5_operador_registra_pero_no_liquida_ni_crea_unidades(self):
        self.ingresar(OPERADOR)
        self.assertEqual(self.c.get("/lecturas").status_code, 200)
        self.assertEqual(self.c.get("/generacion").status_code, 200)
        self.assertEqual(self.c.post(f"/liquidar/{JUNIO}").status_code, 403)
        self.assertEqual(self.c.get("/unidades/nueva").status_code, 403)

    def test_c5_administrador_tiene_acceso_completo(self):
        self.ingresar(ADMIN)
        for ruta in ("/", "/unidades", "/lecturas", "/generacion", "/liquidacion", "/unidades/nueva"):
            self.assertEqual(self.c.get(ruta).status_code, 200, ruta)

    def test_c6_registros_quedan_con_el_usuario_de_la_sesion(self):
        self.ingresar(OPERADOR)
        id_oper = q("SELECT id_usuario FROM usuario WHERE correo = %s", (OPERADOR[0],))[0]["id_usuario"]
        self.c.post("/generacion", data={"id_periodo": JUNIO, "energia_kwh": "3120",
                                         "tarifa_cop": "862.30"}, follow_redirects=True)
        ini, fin = LECTURAS_JUNIO[1]
        self.c.post("/lecturas", data={"id_periodo": JUNIO, "id_medidor": 1,
                                       "lectura_inicial": ini, "lectura_final": fin},
                    follow_redirects=True)
        gen = q("SELECT registrado_por FROM generacion_solar WHERE id_periodo = %s", (JUNIO,))
        lec = q("SELECT registrado_por FROM lectura_medidor WHERE id_periodo = %s AND id_medidor = 1",
                (JUNIO,))
        self.assertEqual(gen[0]["registrado_por"], id_oper)
        self.assertEqual(lec[0]["registrado_por"], id_oper)

    def test_c7_cerrar_sesion(self):
        self.ingresar(ADMIN)
        r = self.c.post("/logout", follow_redirects=True)
        self.assertIn("Sesión cerrada.", self.texto(r))
        self.assertEqual(self.c.get("/").status_code, 302)

    def test_c7_sesion_expira_por_inactividad(self):
        self.assertEqual(aplicacion.app.config["PERMANENT_SESSION_LIFETIME"], timedelta(minutes=30))
        anterior = aplicacion.app.config["PERMANENT_SESSION_LIFETIME"]
        aplicacion.app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(seconds=1)
        try:
            self.ingresar(ADMIN)
            self.assertEqual(self.c.get("/").status_code, 200)
            time.sleep(2.1)
            r = self.c.get("/")
            self.assertEqual(r.status_code, 302)
            self.assertIn("/login", r.headers["Location"])
        finally:
            aplicacion.app.config["PERMANENT_SESSION_LIFETIME"] = anterior

    def test_no_redirige_a_sitios_externos(self):
        r = self.c.post("/login?siguiente=//sitio-malo.com",
                        data={"correo": ADMIN[0], "contrasenia": ADMIN[1]})
        self.assertEqual(r.status_code, 302)
        self.assertNotIn("sitio-malo", r.headers["Location"])


class TestHU06RegistroUnidades(BaseSprint2):
    def setUp(self):
        super().setUp()
        self.ingresar(ADMIN)

    def test_c1_c2_registra_unidad_y_medidor(self):
        r = self.nueva_unidad()
        self.assertIn("Unidad P108-501 registrada con su medidor MED-ABB-01200", self.texto(r))
        u = q("SELECT id_unidad, coeficiente_participacion, activa FROM unidad_privada "
              "WHERE codigo_unidad = 'P108-501'")
        self.assertEqual(len(u), 1)
        self.assertEqual(u[0]["coeficiente_participacion"], Decimal("7.5000"))
        m = q("SELECT numero_serie, estado FROM medidor WHERE id_unidad = %s", (u[0]["id_unidad"],))
        self.assertEqual(m[0]["numero_serie"], "MED-ABB-01200")
        self.assertEqual(m[0]["estado"], "ACTIVO")

    def test_c1_c2_no_permite_codigo_correo_ni_serie_duplicados(self):
        casos = [({"codigo_unidad": "P108-101"}, "Ya existe una unidad con el código P108-101"),
                 ({"correo_electronico": q("SELECT correo_electronico FROM unidad_privada LIMIT 1")
                   [0]["correo_electronico"]}, "Ese correo ya está registrado"),
                 ({"numero_serie": "MED-ABB-00231"}, "Ya existe un medidor con la serie")]
        antes = q("SELECT COUNT(*) AS n FROM unidad_privada")[0]["n"]
        for cambio, mensaje in casos:
            r = self.nueva_unidad(**cambio)
            self.assertEqual(r.status_code, 400)
            self.assertIn(mensaje, self.texto(r))
        self.assertEqual(q("SELECT COUNT(*) AS n FROM unidad_privada")[0]["n"], antes)

    def test_c3_coeficiente_fuera_de_rango(self):
        for valor in ("0", "-3", "120", "abc"):
            r = self.nueva_unidad(coeficiente=valor)
            self.assertEqual(r.status_code, 400, valor)
            self.assertIn("El coeficiente debe ser un número mayor que 0 y hasta 100", self.texto(r))

    def test_c3_suma_de_coeficientes_no_supera_100(self):
        total = q("SELECT SUM(coeficiente_participacion) AS t FROM unidad_privada "
                  "WHERE activa = TRUE")[0]["t"]
        disponible = Decimal("100") - total
        r = self.nueva_unidad(coeficiente=str(disponible + Decimal("0.01")))
        self.assertEqual(r.status_code, 400)
        self.assertIn("superaría el 100 %", self.texto(r))
        r = self.nueva_unidad(coeficiente=str(disponible))
        self.assertIn("registrada", self.texto(r))
        self.assertEqual(q("SELECT SUM(coeficiente_participacion) AS t FROM unidad_privada "
                           "WHERE activa = TRUE")[0]["t"], Decimal("100.0000"))

    def test_c4_aparece_en_listado_y_participa_en_la_liquidacion(self):
        self.nueva_unidad()
        self.assertIn("P108-501", self.texto(self.c.get("/unidades")))
        r = self.c.post(f"/liquidar/{JUNIO}", follow_redirects=True)
        self.assertIn("P108-501", self.texto(r))  # la falta de lectura de la nueva unidad se reporta

    def test_c5_solo_el_administrador_registra(self):
        self.c.post("/logout")
        self.ingresar(OPERADOR)
        self.assertEqual(self.nueva_unidad().status_code, 403)
        self.assertEqual(q("SELECT COUNT(*) AS n FROM unidad_privada "
                           "WHERE codigo_unidad = 'P108-501'")[0]["n"], 0)


class TestT10Integrada(BaseSprint2):
    def test_tres_roles_y_unidad_nueva_en_liquidacion(self):
        """Admin crea la unidad; operador registra datos; auditor consulta; admin liquida."""
        self.ingresar(ADMIN)
        self.nueva_unidad(coeficiente="5")
        id_med = q("SELECT m.id_medidor FROM medidor m JOIN unidad_privada u ON u.id_unidad = m.id_unidad "
                   "WHERE u.codigo_unidad = 'P108-501'")[0]["id_medidor"]
        self.c.post("/logout")

        self.ingresar(OPERADOR)
        self.c.post("/generacion", data={"id_periodo": JUNIO, "energia_kwh": "3120",
                                         "tarifa_cop": "862.30"}, follow_redirects=True)
        lecturas = dict(LECTURAS_JUNIO)
        lecturas[id_med] = (Decimal("0"), Decimal("250.000"))
        for med, (ini, fin) in lecturas.items():
            self.c.post("/lecturas", data={"id_periodo": JUNIO, "id_medidor": med,
                                           "lectura_inicial": ini, "lectura_final": fin},
                        follow_redirects=True)
        self.assertEqual(self.c.post(f"/liquidar/{JUNIO}").status_code, 403)
        self.c.post("/logout")

        self.ingresar(AUDITOR)
        self.assertEqual(self.c.get("/liquidacion").status_code, 200)
        self.c.post("/logout")

        self.ingresar(ADMIN)
        r = self.c.post(f"/liquidar/{JUNIO}", follow_redirects=True)
        self.assertIn("liquidado", self.texto(r))
        f = q("SELECT f.valor_bruto_cop FROM factura_interna f JOIN unidad_privada u "
              "ON u.id_unidad = f.id_unidad WHERE u.codigo_unidad = 'P108-501' AND f.id_periodo = %s",
              (JUNIO,))
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0]["valor_bruto_cop"], Decimal("215575.00"))  # 250 kWh × 862,30


if __name__ == "__main__":
    unittest.main()
