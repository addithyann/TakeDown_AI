import 'package:flutter/material.dart';
import '../services/api_service.dart';

class QuarantineTab extends StatelessWidget {
  final Map<String, dynamic>? data;
  final VoidCallback onRefresh;
  const QuarantineTab({super.key, required this.data, required this.onRefresh});

  @override
  Widget build(BuildContext context) {
    final quarantine = (data?['quarantine'] as List?) ?? [];
    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 8),
          child: SizedBox(
            width: double.infinity,
            child: ElevatedButton.icon(
              onPressed: () async {
                await ApiService.unblockAll();
                onRefresh();
              },
              icon: const Icon(Icons.lock_open_rounded, size: 16),
              label: const Text('RELEASE ALL QUARANTINES',
                  style: TextStyle(
                      fontWeight: FontWeight.w800, letterSpacing: 1.5,
                      fontSize: 12)),
              style: ElevatedButton.styleFrom(
                backgroundColor: const Color(0xFFf43f5e).withOpacity(0.15),
                foregroundColor: const Color(0xFFf43f5e),
                side: const BorderSide(color: Color(0xFFf43f5e)),
                padding: const EdgeInsets.symmetric(vertical: 14),
                shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(16)),
              ),
            ),
          ),
        ),
        Expanded(
          child: quarantine.isEmpty
              ? const Center(
                  child: Text('✅  No IPs in quarantine.',
                      style: TextStyle(
                          color: Color(0xFF10b981),
                          fontSize: 14, fontWeight: FontWeight.w600)))
              : RefreshIndicator(
                  color: const Color(0xFF10b981),
                  onRefresh: () async => onRefresh(),
                  child: ListView.builder(
                    padding: const EdgeInsets.symmetric(horizontal: 16),
                    itemCount: quarantine.length,
                    itemBuilder: (ctx, i) {
                      final q = quarantine[i];
                      return Container(
                        margin: const EdgeInsets.only(bottom: 10),
                        padding: const EdgeInsets.all(18),
                        decoration: BoxDecoration(
                          color: const Color(0xFF0f172a),
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(
                              color: Colors.white.withOpacity(0.05)),
                        ),
                        child: Row(
                          children: [
                            Expanded(
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text(q['ip_address'] ?? '',
                                      style: const TextStyle(
                                          fontFamily: 'Courier',
                                          fontSize: 15,
                                          fontWeight: FontWeight.w800,
                                          color: Colors.white)),
                                  const SizedBox(height: 4),
                                  Text(q['threat_type'] ?? '',
                                      style: TextStyle(
                                          color: Colors.white.withOpacity(0.4),
                                          fontSize: 11)),
                                  Text(q['last_seen'] ?? '',
                                      style: TextStyle(
                                          color: Colors.white.withOpacity(0.25),
                                          fontSize: 10)),
                                ],
                              ),
                            ),
                            Column(
                              children: [
                                Text('${q['hit_count']}',
                                    style: const TextStyle(
                                        color: Color(0xFFf43f5e),
                                        fontSize: 28,
                                        fontWeight: FontWeight.w800)),
                                const Text('hits',
                                    style: TextStyle(
                                        color: Colors.white38, fontSize: 10)),
                                const SizedBox(height: 8),
                                GestureDetector(
                                  onTap: () async {
                                    await ApiService.unbanIp(q['ip_address']);
                                    onRefresh();
                                  },
                                  child: Container(
                                    padding: const EdgeInsets.symmetric(
                                        horizontal: 12, vertical: 6),
                                    decoration: BoxDecoration(
                                      color: const Color(0xFF10b981)
                                          .withOpacity(0.1),
                                      borderRadius: BorderRadius.circular(20),
                                      border: Border.all(
                                          color: const Color(0xFF10b981)),
                                    ),
                                    child: const Text('RELEASE',
                                        style: TextStyle(
                                            color: Color(0xFF10b981),
                                            fontSize: 9,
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
                ),
        ),
      ],
    );
  }
}
