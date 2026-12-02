<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg"/><img src="assets/hero-light.svg" width="100%" alt="Terminal: Manuel García, software engineer y AI orchestrator: arquitectura, backend, apps, agentes de IA y motion 2D/3D."/></picture>
</p>

<p align="center">
<a href="https://www.linkedin.com/in/manuel-alejandro-garc%C3%ADa-207b28230/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
</p>

**Software Engineer & AI Orchestrator.**

Me apasiona construir, y me tomo en serio cómo se construye. Diseño productos de punta a punta (arquitectura, backend, apps y web) con un equipo de agentes de IA que armé y dirijo yo: cada uno con su especialidad, su modelo y sus límites.

La IA me da velocidad; el control lo pongo yo. Nada arranca sin plan, nada toca pagos, datos o producción sin guardas, y nada se da por terminado sin una verificación que lo pruebe. Así el futuro se vuelve algo que se puede auditar, no una apuesta.

Y cuando no estoy en la terminal, estoy animando: videos 2D y 3D con un pipeline que también construí yo.

```ts
const manuel = {
  rol:      "Software Engineer & AI Orchestrator",
  backend:  ["NestJS", "Node.js", "PostgreSQL", "APIs REST", "auth JWT + OAuth"],
  ia:       ["Claude Code", "orquestación por capas", "subagentes", "hooks", "MCP"],
  motion:   ["video 2D y 3D", "Remotion", "Three.js"],
  método:   "spec → plan → código → verificación",
  regla:    "lo irreversible pasa por un humano",
};
```

## ▍ En producción

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/cachibache-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/cachibache-light.svg"/><img src="assets/cachibache-light.svg" width="100%" alt="CachiBache: app ciudadana para reportar baches con foto y GPS, mapa y seguimiento por estados, panel de administración, push y reportes en PDF. NestJS, PostgreSQL, React Native, Expo y Railway."/></picture>

<sub>Proyecto de la facultad, hecho en equipo y llevado a producción: API NestJS en Railway y APK de Android. Repo: <a href="https://github.com/Manuelgarcia1/CachiBache">CachiBache</a>.</sub>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/ebooks-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/ebooks-light.svg"/><img src="assets/ebooks-light.svg" width="100%" alt="Fábrica de tiendas de ebook: un agente propio que levanta una tienda entera, del ebook a la landing, el cobro con Mercado Pago, la entrega automática, el panel, el CI/CD y la primera campaña. Cuatro tiendas en vivo."/></picture>

<sub>Un proceso escrito una sola vez y convertido en herramienta: pido una tienda nueva y el agente la construye paso a paso, con specs encadenadas y verificación en cada etapa. De cada tienda solo se diseña de cero la landing. Ya son cuatro en producción.</sub>

## ▍ Cómo trabajo con IA

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/orquestador-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/orquestador-light.svg"/><img src="assets/orquestador-light.svg" width="100%" alt="Ruteo de IA por capas: el director clasifica cada pedido y le asigna un nivel de modelo de M0 a M5; todo cambio cierra con un verificador."/></picture>

Armé mi propio **orquestador sobre Claude Code**: un director que conversa, clasifica y delega en una veintena de subagentes especialistas (datos, backend, interfaces, seguridad, tests, revisión).

- **Modelos por capas.** Seis niveles, de Haiku a Fable. Cada tarea va al más bajo que la resuelve: lo mecánico no gasta un modelo grande y lo difícil no se le da a uno chico. Menos tokens, menos tiempo, mismo resultado.
- **Verificación obligatoria.** Todo cambio cierra con un verificador que corre tests, tipos, lint y build contra el criterio de aceptación. Si falla, se reintenta y después se escala un nivel, con el informe.
- **Aprende de sí mismo.** Cada escalada deja una lección («tipo de tarea → nivel que funcionó») que ajusta el ruteo siguiente.
- **Entornos seguros.** Hooks que avisan cuando un pedido entra en zona de riesgo (auth, pagos, migraciones, borrados, secretos, producción). Ahí escribe el modelo más fuerte, revisa uno superior y lo irreversible espera mi confirmación. Los tests no se tocan para que pasen.
- **Contexto ordenado.** Memoria persistente entre sesiones, una ficha por repo, planes en `docs/planes/` con su bitácora y un hook que comprime la salida de la terminal para no gastar contexto.

## ▍ Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"/><source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg"/><img src="assets/stack-light.svg" width="100%" alt="Stack en forma de teclado. Backend: TypeScript, Node.js, NestJS, PostgreSQL, TypeORM, Prisma, Redis, Supabase. Web y app: Next.js, React, React Native, Expo, Astro, Tailwind, Angular. IA: Claude Code, subagentes, hooks, skills, MCP, memoria. Ops: Docker, GitHub Actions, Vercel, Railway, Linux y VPS, Playwright, Jest. Motion: Remotion, Three.js, React Three Fiber, GSAP, Framer Motion, Figma."/></picture>

Además: Mercado Pago (Checkout Pro y webhooks), WhatsApp Cloud API, Meta Pixel + Conversions API, Firebase Cloud Messaging, Cloudinary.

## ▍ Diseño y motion

Hago **videos animados en 2D y 3D** para redes con un pipeline propio: del guion al render final, con control de calidad medido en cada etapa. Remotion y Three.js para la animación, y la misma mano para webs con movimiento (GSAP, Lenis, Framer Motion) y diseño en Figma.

<sub>Los detalles del pipeline los cuento en una charla, no en un README.</sub>

## ▍ Cómo soy trabajando

- **Ordenado por defecto.** Spec antes que código, un plan por feature y una bitácora de lo que se decidió.
- **Lo mínimo que funciona completo.** Sin abstracciones de más, sin features que nadie pidió.
- **Seguridad sin negociar.** Validación en los bordes, secretos fuera del repo, permisos al mínimo.

<p align="center"><sub><code>$ exit 0</code></sub></p>
