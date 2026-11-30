import 'package:flutter/material.dart';

import '../core/catalog.dart';
import '../core/models.dart';
import '../state/app_state.dart';
import 'theme.dart';
import 'widgets.dart';

/// Cor de cada nível de "já estudei".
Color priorColor(Prior p) => switch (p) {
      Prior.none => AppColors.dim,
      Prior.theory => AppColors.blue,
      Prior.theoryReviews => AppColors.teal,
      Prior.theoryQuestions => AppColors.amber,
      Prior.all => AppColors.green,
    };

/// Rótulo curto para a lista (cabe no botão).
String priorShort(Prior p) => switch (p) {
      Prior.none => 'NÃO ESTUDEI',
      Prior.theory => 'TEORIA',
      Prior.theoryReviews => 'TEORIA + REVISÕES',
      Prior.theoryQuestions => 'TEORIA + QUESTÕES',
      Prior.all => 'TUDO',
    };

/// Botão com o nível atual; ao tocar, mostra as opções.
class PriorPicker extends StatelessWidget {
  const PriorPicker({super.key, required this.value, required this.onChanged, this.width = 170, this.hint});
  final Prior? value;
  final ValueChanged<Prior> onChanged;
  final double width;

  /// Texto quando [value] é null (ex.: "aplicar a todos").
  final String? hint;

  @override
  Widget build(BuildContext context) {
    final v = value;
    final color = v == null ? AppColors.gold : priorColor(v);
    return PopupMenuButton<Prior>(
      tooltip: 'O que você já estudou deste assunto',
      initialValue: v,
      onSelected: onChanged,
      itemBuilder: (_) => [
        for (final p in Prior.values)
          PopupMenuItem(
            value: p,
            child: SizedBox(
              width: 320,
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
                Text(p.label, style: AppText.strong(priorColor(p) == AppColors.dim ? AppColors.text : priorColor(p))),
                Text(p.detail, style: AppText.small()),
              ]),
            ),
          ),
      ],
      child: Container(
        width: width,
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        decoration: BoxDecoration(
          color: v == null || v == Prior.none ? AppColors.field : color.withValues(alpha: 0.14),
          borderRadius: BorderRadius.circular(6),
          border: Border.all(color: v == null || v == Prior.none ? AppColors.line : color.withValues(alpha: 0.7)),
        ),
        child: Row(children: [
          Expanded(
            child: Text(v == null ? (hint ?? '') : priorShort(v),
                style: AppText.label(v == null ? AppColors.gold : (v == Prior.none ? AppColors.muted : color)), overflow: TextOverflow.ellipsis),
          ),
          Icon(Icons.arrow_drop_down, size: 18, color: v == null ? AppColors.gold : AppColors.muted),
        ]),
      ),
    );
  }
}

/// Tela "Já estudei": o aluno marca os assuntos que estudou antes e o que tirar do plano de cada um.
Future<void> showPriorDialog(BuildContext context, {String? subjectId}) =>
    showDialog<void>(context: context, builder: (_) => PriorDialog(subjectId: subjectId));

class PriorDialog extends StatefulWidget {
  const PriorDialog({super.key, this.subjectId});

  /// Abre já filtrado nesta matéria.
  final String? subjectId;

  @override
  State<PriorDialog> createState() => _PriorDialogState();
}

class _PriorDialogState extends State<PriorDialog> {
  final Map<String, Prior> draft = {};
  String query = '';
  late String? subjectId = widget.subjectId;

  Prior _current(AppController app, String topicId) => draft[topicId] ?? app.trail!.priorOf(topicId);

  @override
  Widget build(BuildContext context) {
    final app = AppScope.of(context);
    final cat = app.catalog;
    final trail = app.trail!;
    final opt = app.profile.optionId;
    final contest = app.cargo.isContest;

    // Assuntos do ciclo do aluno, por matéria (maior peso primeiro), na ordem do edital.
    final subjects = cat.subjects.where((s) => s.weightFor(opt) > 0).toList()..sort((a, b) => b.weightFor(opt).compareTo(a.weightFor(opt)));
    final bySubject = <Subject, List<Topic>>{};
    for (final s in subjects) {
      final ts = cat.topics.where((t) => t.subjectId == s.id && trail.isActive(t.id)).toList();
      if (contest) ts.sort((a, b) => (cat.contestPosition(opt, a.id) ?? 9999).compareTo(cat.contestPosition(opt, b.id) ?? 9999));
      if (ts.isNotEmpty) bySubject[s] = ts;
    }
    final q = query.trim().toLowerCase();
    bool visible(Topic t) => (subjectId == null || t.subjectId == subjectId) && (q.isEmpty || t.name.toLowerCase().contains(q));

    final all = bySubject.values.expand((x) => x).toList();
    final marked = all.where((t) => _current(app, t.id) != Prior.none).length;
    final removed = all.fold<int>(0, (a, t) => a + _current(app, t.id).removedUnits);
    final changed = draft.entries.where((e) => e.value != trail.priorOf(e.key)).length;

    final size = MediaQuery.sizeOf(context);
    return Dialog(
      insetPadding: const EdgeInsets.all(24),
      child: ConstrainedBox(
        constraints: BoxConstraints(maxWidth: 980, maxHeight: size.height - 48),
        child: Padding(
          padding: const EdgeInsets.fromLTRB(24, 20, 24, 16),
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text('ASSUNTOS QUE VOCÊ JÁ ESTUDOU', style: AppText.h2()),
            const SizedBox(height: 4),
            Text(
              'Marque o que você já estudou antes (em outro curso, por conta própria...). Para cada assunto, escolha o que sai do plano: '
              'só a teoria, teoria e revisões, teoria e questões ou tudo. O cronograma é recalculado a partir de hoje.',
              style: AppText.small(),
            ),
            const SizedBox(height: 12),
            Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
              SizedBox(
                width: 240,
                child: TextField(
                  onChanged: (v) => setState(() => query = v),
                  decoration: const InputDecoration(prefixIcon: Icon(Icons.search, size: 20), hintText: 'Buscar assunto', isDense: true),
                ),
              ),
              ToggleChip(label: 'TODAS', selected: subjectId == null, onTap: () => setState(() => subjectId = null)),
              for (final s in bySubject.keys)
                ToggleChip(label: s.id, selected: subjectId == s.id, color: AppColors.hex(s.colorHex), onTap: () => setState(() => subjectId = s.id)),
            ]),
            const SizedBox(height: 10),
            Expanded(
              child: Container(
                decoration: BoxDecoration(border: Border.all(color: AppColors.lineSoft), borderRadius: BorderRadius.circular(10)),
                child: ListView(children: [
                  for (final e in bySubject.entries)
                    if (e.value.any(visible)) ...[
                      Container(
                        color: AppColors.panel2,
                        padding: const EdgeInsets.fromLTRB(14, 8, 14, 8),
                        child: Row(children: [
                          SubjectTag(e.key),
                          const SizedBox(width: 10),
                          Expanded(child: Text(e.key.name, style: AppText.strong(), overflow: TextOverflow.ellipsis)),
                          Text('MATÉRIA TODA:', style: AppText.label()),
                          const SizedBox(width: 8),
                          PriorPicker(
                            value: null,
                            hint: 'APLICAR A TODOS',
                            onChanged: (p) => setState(() {
                              for (final t in e.value.where(visible)) {
                                draft[t.id] = p;
                              }
                            }),
                          ),
                        ]),
                      ),
                      for (final t in e.value.where(visible))
                        Container(
                          padding: const EdgeInsets.fromLTRB(14, 6, 14, 6),
                          decoration: const BoxDecoration(border: Border(bottom: BorderSide(color: AppColors.lineSoft))),
                          child: Row(children: [
                            SizedBox(width: 34, child: Text('${t.n}', style: AppText.small(AppColors.dim))),
                            Expanded(child: Text(t.name, style: AppText.body(), maxLines: 2, overflow: TextOverflow.ellipsis)),
                            if (app.data.unitDone.containsKey('${t.id}:T')) ...[
                              const Pill('ESTUDADO NO TATICUM', color: AppColors.green),
                              const SizedBox(width: 8),
                            ],
                            PriorPicker(value: _current(app, t.id), onChanged: (p) => setState(() => draft[t.id] = p)),
                          ]),
                        ),
                    ],
                ]),
              ),
            ),
            const SizedBox(height: 12),
            Row(children: [
              Expanded(
                child: Text(
                  '$marked de ${all.length} assuntos marcados como já estudados · $removed missões fora do plano',
                  style: AppText.small(AppColors.teal),
                ),
              ),
              TextButton(onPressed: () => Navigator.pop(context), child: const Text('CANCELAR')),
              const SizedBox(width: 8),
              ElevatedButton(
                onPressed: changed == 0
                    ? null
                    : () {
                        app.setPriors({
                          for (final e in draft.entries)
                            if (e.value != trail.priorOf(e.key)) e.key: e.value,
                        });
                        toast(context, 'Plano atualizado: $removed missões fora do cronograma.');
                        Navigator.pop(context);
                      },
                child: Text(changed == 0 ? 'SALVAR' : 'SALVAR ($changed)'),
              ),
            ]),
          ]),
        ),
      ),
    );
  }
}
