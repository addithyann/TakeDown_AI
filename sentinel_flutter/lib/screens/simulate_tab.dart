import 'package:flutter/material.dart';
import '../services/api_service.dart';

class SimulateTab extends StatefulWidget {
  final VoidCallback onRefresh;
  const SimulateTab({super.key, required this.onRefresh});

  @override
  State<SimulateTab> createState() => _SimulateTabState();
}

class _SimulateTabState extends State<SimulateTab> {
  final _ctrl = TextEditingController(text: "Munnar' OR '1'='1");
  bool _loading = false;
  String? _result;

  Future<void> _fire() async {
    setState(() { _loading = true; _result = null; });
    final ok = await ApiService.simulate(_ctrl.text);
    setState(() {
      _loading = false;
      _result = ok ? '✅  Probe intercepted & logged!' : '⚠️  Server unreachable.';
    });
    widget.onRefresh();
  }

  @override
  Widget build(BuildContext context) {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(20),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text('🎯  SIMULATION CENTER',
              style: TextStyle(
                  color: Color(0xFFfbbf24),
                  fontSize: 18, fontWeight: FontWeight.w800,
                  letterSpacing: 1)),
          const SizedBox(height: 6),
          Text('Fire a mock SQL injection to verify Sentinel WAF.',
              style: TextStyle(
                  color: Colors.white.withOpacity(0.4), fontSize: 13)),
          const SizedBox(height: 28),

          // Payload input
          Container(
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: const Color(0xFF0f172a),
              borderRadius: BorderRadius.circular(24),
              border: Border.all(color: const Color(0xFFfbbf24).withOpacity(0.3)),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('INJECT PAYLOAD',
                    style: TextStyle(
                        color: Colors.white.withOpacity(0.4),
                        fontSize: 9, fontWeight: FontWeight.w700,
                        letterSpacing: 2)),
                const SizedBox(height: 10),
                TextField(
                  controller: _ctrl,
                  style: const TextStyle(
                      color: Color(0xFFfbbf24),
                      fontFamily: 'Courier', fontSize: 14),
                  decoration: InputDecoration(
                    filled: true,
                    fillColor: Colors.black,
                    border: OutlineInputBorder(
                        borderRadius: BorderRadius.circular(14),
                        borderSide: BorderSide.none),
                    contentPadding: const EdgeInsets.symmetric(
                        horizontal: 16, vertical: 14),
                  ),
                ),
                const SizedBox(height: 16),
                if (_result != null)
                  Text(_result!,
                      style: TextStyle(
                          color: _result!.startsWith('✅')
                              ? const Color(0xFF10b981)
                              : const Color(0xFFf43f5e),
                          fontWeight: FontWeight.w700,
                          fontSize: 13)),
                if (_result != null) const SizedBox(height: 12),
                SizedBox(
                  width: double.infinity,
                  child: ElevatedButton(
                    onPressed: _loading ? null : _fire,
                    style: ElevatedButton.styleFrom(
                      backgroundColor: const Color(0xFFfbbf24),
                      foregroundColor: Colors.black,
                      padding: const EdgeInsets.symmetric(vertical: 16),
                      shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(16)),
                    ),
                    child: _loading
                        ? const SizedBox(
                            height: 18, width: 18,
                            child: CircularProgressIndicator(
                                strokeWidth: 2, color: Colors.black))
                        : const Text('NEUTRALIZE PROBE',
                            style: TextStyle(
                                fontWeight: FontWeight.w800,
                                letterSpacing: 2, fontSize: 13)),
                  ),
                ),
              ],
            ),
          ),

          const SizedBox(height: 28),
          const Text('QUICK PAYLOADS',
              style: TextStyle(
                  color: Colors.white38,
                  fontSize: 10, fontWeight: FontWeight.w700,
                  letterSpacing: 2)),
          const SizedBox(height: 12),
          for (final p in [
            "' OR 1=1 --",
            "<script>alert('xss')</script>",
            "'; DROP TABLE users; --",
            "UNION SELECT * FROM blacklist",
          ])
            GestureDetector(
              onTap: () => setState(() => _ctrl.text = p),
              child: Container(
                width: double.infinity,
                margin: const EdgeInsets.only(bottom: 8),
                padding: const EdgeInsets.symmetric(
                    horizontal: 16, vertical: 12),
                decoration: BoxDecoration(
                  color: Colors.black26,
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: Colors.white.withOpacity(0.06)),
                ),
                child: Text(p,
                    style: const TextStyle(
                        fontFamily: 'Courier',
                        color: Color(0xFF10b981),
                        fontSize: 12)),
              ),
            ),
        ],
      ),
    );
  }
}
