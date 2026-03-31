import 'package:flutter/material.dart';

class RoadmapTab extends StatefulWidget {
  const RoadmapTab({super.key});

  @override
  State<RoadmapTab> createState() => _RoadmapTabState();
}

class _RoadmapTabState extends State<RoadmapTab> {
  final List<bool> _deployed = [false, false, false, false];
  int get _count => _deployed.where((e) => e).length;

  final _phases = [
    {'emoji': '🔐', 'title': 'Phase 1: Zero-Trust',
     'desc': 'Self-rotating JWT clusters & auth-bypass neutralization.',
     'color': 0xFFfbbf24},
    {'emoji': '📦', 'title': 'Phase 2: AES-Vault',
     'desc': 'AES-256 field-level encryption for logistics database.',
     'color': 0xFF10b981},
    {'emoji': '🌏', 'title': 'Phase 3: Edge-WASM',
     'desc': 'Ultra-low latency neutralization at WASM edge nodes.',
     'color': 0xFFec4899},
    {'emoji': '🤖', 'title': 'Phase 4: ML Cluster',
     'desc': 'Behavioral AI for botnet and IP clustering detection.',
     'color': 0xFFf59e0b},
  ];

  @override
  Widget build(BuildContext context) {
    final integrity = (98.4 + _count * 0.4).clamp(0.0, 99.9);
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text('🗺️  HARDENING ROADMAP',
              style: TextStyle(
                  color: Color(0xFF6366f1),
                  fontSize: 18, fontWeight: FontWeight.w800,
                  letterSpacing: 1)),
          const SizedBox(height: 8),
          Text('Deploy security phases live during presentation.',
              style: TextStyle(
                  color: Colors.white.withOpacity(0.4), fontSize: 13)),
          const SizedBox(height: 20),

          // Integrity bar
          Container(
            padding: const EdgeInsets.all(18),
            decoration: BoxDecoration(
              color: const Color(0xFF0f172a),
              borderRadius: BorderRadius.circular(20),
              border: Border.all(
                  color: const Color(0xFF10b981).withOpacity(0.3)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    const Text('PERIMETER INTEGRITY',
                        style: TextStyle(
                            color: Colors.white38,
                            fontSize: 10, fontWeight: FontWeight.w700,
                            letterSpacing: 1.5)),
                    Text('${integrity.toStringAsFixed(1)}%',
                        style: const TextStyle(
                            color: Color(0xFF10b981),
                            fontSize: 20, fontWeight: FontWeight.w800)),
                  ],
                ),
                const SizedBox(height: 12),
                ClipRRect(
                  borderRadius: BorderRadius.circular(6),
                  child: LinearProgressIndicator(
                    value: integrity / 100,
                    minHeight: 8,
                    backgroundColor: Colors.white10,
                    valueColor: const AlwaysStoppedAnimation(Color(0xFF10b981)),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 20),

          for (int i = 0; i < _phases.length; i++) ...[
            _phaseCard(i),
            const SizedBox(height: 12),
          ],
        ],
      ),
    );
  }

  Widget _phaseCard(int i) {
    final p = _phases[i];
    final color = Color(p['color'] as int);
    final deployed = _deployed[i];
    return AnimatedContainer(
      duration: const Duration(milliseconds: 400),
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: const Color(0xFF0f172a),
        borderRadius: BorderRadius.circular(22),
        border: Border.all(
            color: deployed ? const Color(0xFF10b981) : Colors.white.withOpacity(0.06),
            width: deployed ? 1.5 : 1),
      ),
      child: Row(
        children: [
          Text(p['emoji'] as String, style: const TextStyle(fontSize: 32)),
          const SizedBox(width: 16),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(p['title'] as String,
                    style: TextStyle(
                        color: color, fontSize: 14,
                        fontWeight: FontWeight.w800)),
                const SizedBox(height: 4),
                Text(p['desc'] as String,
                    style: TextStyle(
                        color: Colors.white.withOpacity(0.35),
                        fontSize: 11)),
              ],
            ),
          ),
          const SizedBox(width: 12),
          GestureDetector(
            onTap: deployed
                ? null
                : () => setState(() => _deployed[i] = true),
            child: AnimatedContainer(
              duration: const Duration(milliseconds: 400),
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              decoration: BoxDecoration(
                color: deployed
                    ? const Color(0xFF10b981).withOpacity(0.15)
                    : color.withOpacity(0.1),
                borderRadius: BorderRadius.circular(14),
                border: Border.all(
                    color: deployed ? const Color(0xFF10b981) : color),
              ),
              child: Text(
                deployed ? '✅ LIVE' : 'DEPLOY',
                style: TextStyle(
                    color: deployed ? const Color(0xFF10b981) : color,
                    fontSize: 10, fontWeight: FontWeight.w800),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
