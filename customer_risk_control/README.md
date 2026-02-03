# 🛡️ Control de Riesgo del Cliente - Odoo 18

## 📋 Descripción

Módulo profesional para **Odoo 18** que implementa un sistema completo de control de nivel de riesgo del cliente, integrando validaciones automáticas en el proceso de ventas y un sistema de auditoría de cambios.

---

## ✨ Características Principales

### 🎯 Gestión de Riesgo en Contactos

- **Campo de Nivel de Riesgo** (0-100)
- **Clasificación Automática por Colores**:
  - 🔴 **0-50**: Riesgo Alto (Bloquea ventas)
  - 🟡 **51-85**: Riesgo Medio (Permite con advertencia)
  - 🟢 **86-100**: Riesgo Bajo (Cliente confiable)
- **UI/UX Moderna y Profesional**
- **Barra de Progreso Visual**
- **Badges y Etiquetas de Estado**

### 🚫 Validaciones en Órdenes de Venta

#### Riesgo Alto (0-50)
- ❌ **Bloquea confirmación** de órdenes de venta
- 🚨 **Mensaje de error claro** con acciones requeridas
- 🔔 **Notificaciones** en el chatter del cliente

#### Riesgo Medio (51-85)
- ✅ **Permite confirmación** con advertencia
- ⚠️ **Mensajes informativos** en la orden
- 📝 **Registro en chatter** al confirmar

#### Riesgo Bajo (86-100)
- ✅ **Confirmación sin restricciones**
- ✔️ **Mensaje de confianza** al vendedor

#### Sin Configurar
- ❌ **Obliga a configurar** antes de confirmar
- 📋 **Validación obligatoria**

### 📊 Historial de Cambios

- **Registro automático** de todos los cambios
- **Información completa**:
  - Valor anterior y nuevo
  - Categoría anterior y nueva
  - Usuario que realizó el cambio
  - Fecha y hora exacta
  - Notas del cambio
- **Vista de auditoría** con filtros avanzados
- **Indicadores visuales** de mejora/empeoramiento

### 🔔 Sistema de Notificaciones

- **Alertas en el chatter** cuando el riesgo cambia a alto
- **Mensajes en órdenes de venta** según nivel de riesgo
- **Warnings al seleccionar** clientes de alto riesgo
- **Templates de email** para notificaciones

---

## 🚀 Instalación

### Requisitos Previos

- **Odoo 18.0**
- Módulos base de Odoo instalados:
  - `base`
  - `sale_management`
  - `contacts`

### Pasos de Instalación

1. **Clonar o copiar el módulo** en tu directorio de addons:
```bash
cd /path/to/odoo/addons
git clone [URL_DEL_REPOSITORIO] customer_risk_control
```

2. **Actualizar lista de aplicaciones** en Odoo:
   - Ir a **Aplicaciones**
   - Hacer clic en **Actualizar lista de aplicaciones**

3. **Instalar el módulo**:
   - Buscar "Control de Riesgo del Cliente"
   - Hacer clic en **Instalar**

---

## 📖 Guía de Uso

### 1️⃣ Configurar Nivel de Riesgo del Cliente

1. Ir a **Contactos**
2. Abrir la ficha del cliente
3. Ir a la pestaña **"Nivel de Riesgo"**
4. Ingresar un valor entre **0 y 100**
5. Agregar **notas** si es necesario
6. Guardar

**Visualización:**
- Barra de progreso con color según nivel
- Badge de categoría
- Guía de niveles
- Botón de historial (si existen cambios)

### 2️⃣ Crear Órdenes de Venta

1. Ir a **Ventas → Órdenes → Cotizaciones**
2. Crear una nueva orden
3. Seleccionar cliente
4. El sistema mostrará automáticamente:
   - Alerta de riesgo (si aplica)
   - Mensaje informativo
   - Estado del botón de confirmación

**Comportamiento según nivel:**

- **Riesgo Alto**: Botón "Confirmar" deshabilitado, se muestra "Ver Info. Riesgo Cliente"
- **Riesgo Medio**: Botón "Confirmar" habilitado con advertencia
- **Riesgo Bajo**: Confirmación normal con mensaje de confianza
- **Sin Configurar**: Error al intentar confirmar

### 3️⃣ Ver Historial de Cambios

**Desde el Cliente:**
1. Abrir ficha del cliente
2. Hacer clic en el botón **"Historial"** (muestra cantidad de cambios)
3. Ver lista completa de cambios

**Desde el Menú:**
1. Ir a **Ventas → Historial de Riesgo**
2. Ver todos los cambios de riesgo del sistema
3. Filtrar por fecha, cliente, usuario, impacto, etc.

---

## 🎨 Interfaz de Usuario

### Vista de Cliente

```
┌─────────────────────────────────────────┐
│  Control de Riesgo del Cliente          │
│  ────────────────────────────────────   │
│                                         │
│  Nivel de Riesgo: [75] / 100           │
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░░░░░░             │
│                                         │
│  🟡 Cliente con riesgo moderado         │
│                                         │
│  Guía de Niveles:                       │
│  🔴 0-50: Riesgo Alto                   │
│  🟡 51-85: Riesgo Medio                 │
│  🟢 86-100: Riesgo Bajo                 │
└─────────────────────────────────────────┘
```

### Vista de Orden de Venta

**Riesgo Alto:**
```
╔═══════════════════════════════════════╗
║ 🔴 RIESGO ALTO - ORDEN BLOQUEADA      ║
║                                       ║
║ El cliente presenta un nivel de       ║
║ riesgo alto (Nivel: 35/100).          ║
║                                       ║
║ ❌ No es posible confirmar la orden   ║
╚═══════════════════════════════════════╝
```

**Riesgo Medio:**
```
╔═══════════════════════════════════════╗
║ 🟡 RIESGO MEDIO - VALIDACIÓN          ║
║    RECOMENDADA                        ║
║                                       ║
║ Se recomienda validar las condiciones ║
║ comerciales antes de confirmar.       ║
╚═══════════════════════════════════════╝
```

---


## 🎯 Casos de Uso

### Caso 1: Cliente Nuevo

1. Crear contacto nuevo
2. **Riesgo = 0** (no configurado)
3. Al intentar vender → **Error**: "Debe configurar nivel de riesgo"
4. Configurar riesgo según análisis crediticio
5. Ahora se puede vender según el nivel asignado

### Caso 2: Cliente que Empeora

1. Cliente tiene **riesgo = 90** (bajo)
2. Empieza a tener problemas de pago
3. Actualizar **riesgo = 40** (alto)
4. Sistema registra el cambio en historial
5. Envía notificación automática
6. **Bloquea nuevas ventas** automáticamente

### Caso 3: Auditoría de Cambios

1. Gerencia quiere revisar cambios de riesgo
2. Va a **Ventas → Historial de Riesgo**
3. Filtra por fecha o cliente
4. Ve quién cambió qué y cuándo
5. Analiza tendencias y toma decisiones

---


## 📞 Soporte

Para reportar bugs, solicitar funcionalidades o contribuir:

- **Email**: sp9387570@gmail.com
- 

---

## 📄 Licencia

LGPL-3 - Ver archivo LICENSE para más detalles

---


## 📝 Changelog

### Version 1.0.0 (2026-01-27)

#### ✨ Nuevas Funcionalidades
- Campo de nivel de riesgo en contactos (0-100)
- Clasificación automática por colores
- Validaciones en órdenes de venta
- Historial de cambios completo
- Sistema de notificaciones
- UI/UX moderna y profesional
- Templates de email
- Filtros y búsquedas avanzadas

#### 🎨 Diseño
- Barra de progreso visual
- Badges de categoría
- Alertas con gradientes
- Iconos y colores corporativos
- Responsive design

#### 🔒 Seguridad
- Control de acceso por grupos
- Validaciones de rango
- Auditoría completa

---

## 🎓 Recursos Adicionales

### Videos Tutoriales
- [Cómo instalar el módulo]
- [Configuración inicial]
- [Uso diario del sistema]

### Documentación Técnica
- [API Reference]
- [Guía de desarrollo]
- [Mejores prácticas]

---

## ⭐ Agradecimientos

Desarrollado con ❤️ para Odoo 18

**Características destacadas:**
- ✅ Compatible con Odoo 18
- ✅ Diseño moderno y profesional
- ✅ Validaciones robustas
- ✅ Sistema de auditoría completo
- ✅ UX optimizada para vendedores
- ✅ Fácil de mantener y extender

---

**¡Gracias por usar Control de Riesgo del Cliente!** 🛡️
