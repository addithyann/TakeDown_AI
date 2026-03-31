import 'package:flutter/material.dart';
import '../services/api_service.dart';

class LogsTab extends StatelessWidget {
  final Map<String, dynamic>? data;
  final VoidCallback onRefresh;
  const LogsTab({super.key, required this.data, required this.onRefresh});

  @override
  Widget build(BuildContext context) {
    final logs = (data?['logs'] as List?) ?? [];
    return RefreshIndicator(
      color: const Color(0xFF10b981),
      onRefresh: () async => onRefresh(),
      child: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: logs.isEmpty ? 1 : logs.length,
        itemBuilder: (ctx, i) {
          if (logs.isEmpty) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.only(top: 60),
                child: Text('✅  No threats logged yet.',
                    style: TextStyle(color: Colors.white38, fontSize: 14)),
              ),
            );
          }
          final log = logs[i];
          return Container(
            margin: const EdgeInsets.only(bottom: 10),
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: const Color(0xFF0f172a),
              borderRadius: BorderRadius.circular(20),
              border: Border.all(color: Colors.white.withOpacity(0.05)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    _badge(log['threat_type'] ?? ''),
                    Text(log['source_type'] ?? '',
                        style: const TextStyle(
                            color: Color(0xFFfbbf24),
                            fontSize: 9,
                            fontWeight: FontWeight.w800,
                            letterSpacing: 1)),
                  ],
                ),
                const SizedBox(height: 10),
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(log['timestamp'] ?? '',
                        style: TextStyle(
                            color: Colors.white.withOpacity(0.35),
                            fontSize: 11)),
                    GestureDetector(
                      onTap: () async {
                        await ApiService.banIp(log['ip_address']);
                        onRefresh();
                      },
                      child: Container(
                        padding: const EdgeInsets.symmetric(
                            horizontal: 14, vertical: 5),
                        decoration: BoxDecoration(
                          color: const Color(0xFFf43f5e).withOpacity(0.1),
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(
                              color: const Color(0xFFf43f5e), width: 1),
                        ),
                        child: const Text('BAN',
                            style: TextStyle(
                                color: Color(0xFFf43f5e),
                                fontSize: 10,
                                fontWeight: FontWeight.w800)),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          );
        },
      ),
    );
  }

  Widget _badge(String text) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 4),
        decoration: BoxDecoration(
          color: const Color(0xFFf43f5e).withOpacity(0.1),
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: const Color(0xFFf43f5e)),
        ),
        child: Text(text,
            style: const TextStyle(
                color: Color(0xFFf43f5e),
                fontSize: 9,
                fontWeight: FontWeight.w800)),
      );
}
