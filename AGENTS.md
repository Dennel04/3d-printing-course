# AGENTS.md — 3D Printing & CAD course repo

This repo belongs to a 3-student team working through the "Smart Solutions" /
3D Printing & CAD labs. One repo covers the whole course; each lab gets its
own folder under the matching subject prefix (e.g. `3d-print/lab1/`,
`3d-print/lab2/`, ...).

## Основной принцип работы

Делаем минимум насколько возможно и максимум насколько надо по заданию.
Цель — подтвердить все обязательные требования преподавателя с минимумом
времени, токенов, ресурсов и ручных действий. Экономия не снижает безопасность.

- **Перед началом.** При каждом новом запросе учти `AGENTS.md` и правила
  текущей лабораторной. Начни с её `README.md` (цели, критерии, Arenduspäevik)
  и изучи применимое официальное задание. Определи, что требуется, что уже
  сделано и подтверждено, что осталось и как закрыть это минимальным способом.
- **Объём.** Отделяй обязательные требования от рекомендаций и необязательных
  улучшений. Выбирай самое простое достаточное решение. Избегай функций вне
  задания, необязательного рефакторинга, оптимизации, перепроектирования,
  доработок интерфейсов, лишних файлов, планов, отчётов и промежуточных
  прошивок. Сохраняй масштаб учебного прототипа. Остановись, выполнив
  согласованный объём работы.
- **Готовая работа.** Переиспользуй код, модели, документацию, измерения и
  подтверждённые результаты команды, включая предыдущие лабораторные.
  Ссылайся на первичные доказательства. Создавай замену работающему
  компоненту только при необходимости.
- **Проверки.** Проверяй изменённый код, затронутые интерфейсы и безопасность.
  Полный аудит, новые среды и тесты требуют конкретной причины. Повторяй
  успешные тесты только если изменения затронули проверяемое поведение. Повторяй
  физические измерения при изменении условий или по требованию преподавателя.
  Устраняй причину проблемы минимальным корректным изменением.
- **Самостоятельность.** Выполняй доступную безопасную работу в рамках
  согласованной задачи без промежуточных подтверждений. Объединяй связанные
  действия. При нехватке оборудования, данных или согласования продолжай
  независимую часть. Получай необходимые разрешения на физические действия.
  Согласовывай изменение общих интерфейсов. Не ослабляй защиту самостоятельно.
- **Достоверность.** Различай физическое испытание, программную проверку,
  симуляцию, теоретический расчёт и план. Используй подлинные измерения,
  фотографии, результаты, решения участников и подтверждения оборудования.
  Закрывай критерии по достаточным доказательствам, лабораторную — после
  подтверждения всех обязательных критериев.
- **Общий стенд.** Smart Solutions, 3D Printing и Data Acquisition работают
  с общим оборудованием. GitHub отражает опубликованное состояние. Учитывай
  последние относящиеся к задаче коммиты и параллельную работу участников.
  Согласовывай интерфейсы, размеры, координаты и версии. Переиспользуй общую
  работу и меняй соседний репозиторий только при необходимости.
- **Git.** Сохраняй локальные и чужие изменения. Добавляй в коммит только
  согласованные файлы. При посторонних изменениях не используй `git commit -a`.
  Commit, push, merge и теги требуют разрешения пользователя. Используй
  обычный fast-forward push. Для force push нужно отдельное разрешение.
  Финальный тег ставь после подтверждения обязательных критериев и
  согласования сдачи.
- **Безопасность.** Сохраняй ограничения стенда. Автоматический запуск
  реального движения MG400, насоса, клапана и UV запрещён. Прошивка устройств
  и изменения production требуют разрешения. Соблюдай OwnershipModel,
  ограничения движения и безопасную остановку. После потери связи запрещено
  автоматически возобновлять движение. Соблюдай требования преподавателя
  к физическому аварийному выключателю, камерам, локальному разрешению и
  UV-защите. Храни секреты, пароли, сертификаты с приватными ключами и ключи
  WireGuard вне публикаций.
- **Документация и отчёт.** Общайся преимущественно по-русски, официальную
  документацию лабораторных веди на эстонском. Сохраняй исторические
  результаты и Arenduspäevik, обновляй только необходимые или затронутые
  материалы. Кратко укажи сделанное, подтверждённое, оставшееся или
  заблокированное, а также изменённые и опубликованные файлы.

## What this course is building toward

The shared project is an MG400 cell that assembles a sign by fitting
polycarbonate glass to an AtomS3 and curing the adhesive. 3D Printing & CAD
provides the printed fixtures and tooling. Data Acquisition measures
pressure, dispensing and cycle outcomes. Smart Solutions provides the
station workflow and records those outcomes. Lab 1 demonstrated letter
drawing with a pen holder. Lab 2 tested glass transfers through the
workstation. Lab 3 develops the dispensing and UV tool. Lab 4 prepares a
comparison of the original, manual and generative designs for one part.

## Repo layout

```
3d-print/
  models/              <- ühised ostetud komponentide mudelid (AtomS3, aku, XIAO, veebikaamera); vt models/README.md
  hub/                 <- MG400 Station Hub: robot (Simulation/Real), slot picker, jog, 3D, twin checks; vt hub/README.md
  sim/                 <- ühine töökoha digitaalne kaksik (MG400 URDF, rakis, kokkupõrked); --lab valib labori; vt sim/README.md
  lab1/
    README.md          <- the lab assignment, copied here on day 1, filled in as work happens
    cube/               <- tolerance test print (5x5x5 cm cube, r2cm inner cylinder)
      src/              <- Fusion 360 (or other) source/design files
      stl/              <- exported STL per version
      3mf/              <- sliced PrusaSlicer project per version
    flex-piece/         <- flex/snap test print (bend/break point)
      src/  stl/  3mf/
    pen-holder/         <- the actual tool: spring-loaded pen holder for MG400
      src/  stl/  3mf/
  lab2/
    README.md                <- Lab 2 kontrollnimekiri, otsused ja arenduspäevik
    assignment-EST.md        <- ülesande kohalik koopia; tehnilised parandused README-s
    docs/                    <- mõõtmised, paigutus, katsed, komponendid ja fotod
    reference/               <- töölaua Fusioni referentsfail
    src/                     <- parameetrilised OpenSCADi prototüübid
    atoms3-input-holder/     <- AtomS3 sisendhoidik; src/ stl/ 3mf/
    glass-input-holder/      <- klaasi sisendhoidik; src/ stl/ 3mf/
    ready-parts-input-holder/ <- aku sisend, töökoht ja praagi koht; src/ stl/ 3mf/
    valjundhoidik/           <- heade detailide väljund; src/ stl/ 3mf/
    gridfinity-calibration/  <- kalibreerimishoidik; src/ stl/ 3mf/
    camera-mounts/           <- XIAO tööriistakaamera kinnitus; src/ stl/ 3mf/
    veebikaamera-post/       <- üldvaatekaamera posti versioonid; src/ stl/
    tool-camera/            <- USB diagnostika: firmware/ ja capture.py
    calibration/            <- roboti kalibreerimise abiskript
    gripper-attachment/     <- peatatud haaratsiarendus; src/ stl/
  lab3/
    README.md           <- Lab 3 checklist, known inputs, file index, and devlog
    assignment-EST.md   <- original assignment text, unmodified
    docs/               <- tool_layout.md, tool_offsets.md, leak_test.csv,
                           cycle_test.csv, bom.md, photos/
    nut-pocket-test/    <- small block for nut pocket + print pause test
      src/  stl/  3mf/
    valve-mount/        <- 3/2 solenoid valve mount
      src/  stl/  3mf/
    tool/               <- combined tool: suction cup, syringe, UV lamp, camera
      src/  stl/  3mf/
    purge-cup-holder/   <- Gridfinity holder for the purge cup
      src/  stl/  3mf/
    nozzle-park/        <- dark, covered parking spot for the syringe nozzle
      src/  stl/  3mf/
  lab4/
    README.md           <- tööplaan, kontrollnimekiri, tulemused ja arenduspäevik
    assignment-EST.md   <- õppejõu algne ülesanne
    docs/               <- originaali analüüs, disain, uuringud, katsed, BOM ja integratsioon
    data/test.csv       <- üheksa füüsilise katse tabel
    notebooks/          <- üheksa viilutuse tabel ja analüüs
fusion-tutor/            <- Claude Code tutor for learning Fusion (run `claude` inside it);
                           see fusion-tutor/README.md. Per-student memory in
                           fusion-tutor/people/<github-login>/, team material in shared/.
```

Each lab folder from Lab 2 on also keeps `assignment-EST.md`: the original
assignment text exactly as issued (never edited). The lab `README.md` holds
the team's working version.

Lab 2 erand kasutaja juhisel (23.10.2026): kohalikus `assignment-EST.md`
on ametliku ajakohase allika järgi parandatud esimese kaitsmise kuupäev ja
repo struktuurile vastavad suhtelised lingid. Muu tekst säilib; paranduste
päritolu on kirjas Lab 2 README-s. Seda koopiat ei nimetata muutmata koopiaks.

Each later lab under `3d-print/labN/` should follow the same pattern:
`README.md` (assignment + filled-in answers/devlog) + one subfolder per
physical part, each with `src/` `stl/` `3mf/`.

## Conventions

- **Language:** assignments are issued in Estonian. `README.md` in each lab
  folder stays in Estonian (it's the official template with `KAARDISTA ISE`
  fill-in-the-blank sections) — the student adds Estonian or English notes
  inline. Team chat / dev notes can be in Russian or English; ask Claude to
  translate any Estonian instructions.
- **Versioning parts:** every reprint is a new version — new file, not an
  overwrite. Name iterations like `pen-holder-v1.f3d`, `pen-holder-v2.f3d`,
  and matching `pen-holder-v1.stl`, `pen-holder-v1.3mf`. Note in the README
  what changed and why for each version.
- **Lab 2 fit:** Lab 1 only bounded printer clearance to 0.2–0.4 mm. Treat
  that as a starting range, record whether a CAD value is per-side or total,
  and verify Gridfinity feet and part pockets with physical test prints.
- **Lab 2 CAD:** shared parametric OpenSCAD prototypes may live in `lab2/src/`.
  Once a design is assigned to a physical part and tested, keep its versioned
  source, STL, and 3MF together under that part's folder.
- **Nothing gets deleted.** A wrong measurement stays in the doc with its
  date; the correction goes underneath it, not over it.
- **Devlog entries** live inside each lab's `README.md` under
  "Arenduspäevik" — one entry per work session, appended (not edited later).
- Git tag per lab on submission, e.g. `3d-print-lab1`.

## Tools in play

- Fusion 360 (educational license) for the cube and tolerance parts.
- Any tool that exports STL for the pen holder (Fusion, Blender, ...).
- OpenSCAD for the Lab 2 parametric holder prototypes (install locally to render/export).
- PrusaSlicer for slicing, lab printers, PLA (later maybe PETG).
- MG400 robot arm + Python base package (from the instructor) for the demo.

## Safety notes (for anyone, human or agent, drafting instructions)

- Nozzle runs 200–230 °C — parts come off the bed with a spatula once it's
  cooled, never bare hands on the nozzle/bed.
- Hands stay off the table while the MG400 is powered on; first run of any
  new program goes slow with the e-stop in reach.
- Side cutters cut away from the face.

## For an AI agent picking up work here

- For Lab 2, also read `3d-print/lab2/docs/MG 400 rakis.md`,
  `3d-print/lab2/docs/measurements.md`, and
  `3d-print/lab2/docs/test-procedure.md` before changing CAD, measurements,
  or test records.
- Before Lab 3 CAD work, read `3d-print/lab3/README.md`,
  `3d-print/lab3/assignment-EST.md`, `3d-print/lab3/docs/measurements.md`,
  `3d-print/lab3/docs/test-procedure.md`, and
  `3d-print/lab3/docs/tool_layout.md`. Never substitute datasheet or CAD
  dimensions for physical measurements without an explicit label, and never
  close a physical acceptance criterion without the corresponding real test.
- Lab 3 (25.10.2026): hoia ülesandekoopia ametliku allikaga bait-baidilt
  samana. Kehtib pump → Y → napp / klapp → süstal, klapi kolmas ava on
  atmosfääri; tsükkel on doseerimine → tõstmine → kõvendamine → väljund.
  Arvesta nelja nihet (sh kaamera pildi keskpunkt) ning 500 g piiriga koos
  täis süstla ja klaasiga. Õpetaja klapikinnitus ja pooleli süstlapäis on
  CAD-referentsid; uus hoidik, O-rõngas ja must UV-kate vajavad oma kontrolli.
- Prefer adding new versioned files over overwriting existing STL/3mf/source
  files.
- If asked to translate assignment text, translate faithfully; don't
  editorialize instructor requirements.
