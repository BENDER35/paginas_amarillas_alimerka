<!-- PLATAFORMAS:INICIO -->
## Plataformas: Windows · Android (APK) · Termux y espejo GitHub <-> GitLab

| Plataforma | Versión en este repo | Uso |
|---|---|---|
| Linux | Programa principal del repo (`scripts/AlimerkaContactSearch.csproj`) | Ejecuta el programa como indica el README principal |
| Windows | `windows/paginas-amarillas-alimerka.cmd` / `windows/paginas-amarillas-alimerka.ps1`, o el proyecto .NET: `scripts/AlimerkaContactSearch.csproj` | `powershell -ExecutionPolicy Bypass -File windows\paginas-amarillas-alimerka.ps1 --list` · `windows\paginas-amarillas-alimerka.cmd` |
| Android (APK) | `android/paginas-amarillas-alimerka.apk` (WebView + puente a Termux) | Instala el APK y pulsa «Ejecutar en Termux» (requiere Termux de F-Droid) |
| Termux | `termux/paginas-amarillas-alimerka.sh` | `bash termux/paginas-amarillas-alimerka.sh --install` · `bash termux/paginas-amarillas-alimerka.sh --list` · `bash termux/paginas-amarillas-alimerka.sh --run 1` |

- **Espejo bidireccional automático:** GitHub: https://github.com/BENDER35/paginas_amarillas_alimerka · GitLab: https://gitlab.com/BENDER_5000/paginas_amarillas_alimerka
- GitLab → GitHub: *push mirror* nativo de GitLab (Settings → Repository → Mirroring) + respaldo `mirror-pull-gitlab.yml`.
- GitHub → GitLab: workflow `mirror-to-gitlab.yml` + `scripts/mirror.sh --to gitlab` (sin `--force`; si diverge, avisa).
- Verificar sin escribir: `bash scripts/mirror.sh --to gitlab --verify` y `bash scripts/mirror.sh --to github --verify`.
- Detalle completo y comandos de compilación: [`PLATAFORMAS.md`](PLATAFORMAS.md).
<!-- PLATAFORMAS:FIN -->
