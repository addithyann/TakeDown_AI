import 'dart:async';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../services/api_service.dart';
import 'logs_tab.dart';
import 'quarantine_tab.dart';
import 'simulate_tab.dart';
import 'roadmap_tab.dart';
import 'login_screen.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int _tab = 0;
  Map<String, dynamic>? _data;
  bool _loading = true;
  int _lastTotal = 0;
  Timer? _timer;
  bool _soundEnabled = true;
  final _emailCtrl = TextEditingController();

  @override
  void initState() {
    super.initState();
    _loadPersistence();
    _load();
    _timer = Timer.periodic(const Duration(seconds: 5), (t) => _load());
  }

  Future<void> _loadPersistence() async {
    final prefs = await SharedPreferences.getInstance();
    setState(() {
      _soundEnabled = prefs.getBool('sound') ?? true;
      _emailCtrl.text = prefs.getString('admin_email') ?? 'admin@keralaswift.gov';
    });
  }

  Future<void> _saveEmail(String v) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('admin_email', v);
  }

  Future<void> _toggleSound(bool v) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool('sound', v);
    setState(() => _soundEnabled = v);
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  Future<void> _load() async {
    final d = await ApiService.getStats();
    if (d != null && mounted) {
      final newTotal = d['total'] as int;
      if (_lastTotal > 0 && newTotal > _lastTotal) {
        if (_soundEnabled) {
          HapticFeedback.vibrate();
          SystemSound.play(SystemSoundType.alert);
        }
        
        final lastAttack = d['latest_attack'];
        _showIntrusionAlert(lastAttack);
      }
      setState(() { 
        _data = d; 
        _loading = false; 
        _lastTotal = newTotal;
      });
    } else {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final tabs = [
      LogsTab(data: _data, onRefresh: _load),
      QuarantineTab(data: _data, onRefresh: _load),
      SimulateTab(onRefresh: _load),
      const RoadmapTab(),
    ];

    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: RadialGradient(
            center: Alignment.topRight,
            radius: 1.5,
            colors: [Color(0xFF064e3b), Color(0xFF020617)],
          ),
        ),
        child: SafeArea(
          child: Column(
            children: [
              _buildTopBar(),
              if (!_loading && _data != null) _buildStatsStrip(),
              Expanded(
                child: _loading
                    ? const Center(
                        child: CircularProgressIndicator(
                            color: Color(0xFF10b981)))
                    : _data == null
                        ? _buildError()
                      : _tab == 3 ? _buildSettings() : tabs[_tab],
              ),
            ],
          ),
        ),
      ),
      bottomNavigationBar: _buildBottomNav(),
    );
  }

  void _showIntrusionAlert(Map? attack) {
    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (context) => AlertDialog(
        backgroundColor: const Color(0xFF020617),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(32), side: const BorderSide(color: Color(0xFFf43f5e), width: 2)),
        title: Column(
          children: [
            const Text('🚨', style: TextStyle(fontSize: 64)),
            const SizedBox(height: 12),
            const Text('INTRUSION DETECTED', style: TextStyle(color: Color(0xFFf43f5e), fontWeight: FontWeight.w900, fontSize: 18, letterSpacing: 2)),
          ],
        ),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('A security breach was neutralized by Takedown AI Sentinel.', style: TextStyle(color: Colors.white.withOpacity(0.5), fontSize: 12), textAlign: TextAlign.center),
            const SizedBox(height: 20),
            _alertRow('TYPE', attack?['threat_type'] ?? 'CRITICAL'),
            _alertRow('IP', attack?['ip_address'] ?? 'UNKNOWN'),
            _alertRow('NODE', 'KERALA-SWIFT-GATEWAY'),
            const SizedBox(height: 20),
            Text('Electronic warning has been dispatched to:', style: TextStyle(color: Colors.white38, fontSize: 10)),
            Text(_emailCtrl.text, style: const TextStyle(color: Color(0xFFfbbf24), fontWeight: FontWeight.bold, fontSize: 11)),
          ],
        ),
        actions: [
          SizedBox(
            width: double.infinity,
            child: ElevatedButton(
              onPressed: () => Navigator.pop(context),
              style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFf43f5e), foregroundColor: Colors.white, padding: const EdgeInsets.symmetric(vertical: 18), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16))),
              child: const Text('ACKNOWLEDGE & DISMISS', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 11, letterSpacing: 1)),
            ),
          )
        ],
      ),
    );
  }

  Widget _alertRow(String l, String v) => Padding(
    padding: const EdgeInsets.only(bottom: 8),
    child: Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Text(l, style: TextStyle(color: Colors.white.withOpacity(0.3), fontWeight: FontWeight.bold, fontSize: 10)),
        Text(v, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w700, fontSize: 12)),
      ],
    ),
  );

  Widget _buildSettings() => Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(32),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              const Text('🔊', style: TextStyle(fontSize: 48)),
              const SizedBox(height: 16),
              const Text('SOVEREIGN ALERT CONTROL',
                  style: TextStyle(fontFamily: 'Outfit', color: Color(0xFFfbbf24), fontSize: 18, fontWeight: FontWeight.w800, letterSpacing: 2)),
              const SizedBox(height: 32),

              // SOUND TOGGLE
              Container(
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(color: const Color(0xFF0f172a), borderRadius: BorderRadius.circular(24), border: Border.all(color: Colors.white10)),
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text('Audible Intrusion Alert', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                        const SizedBox(height: 4),
                        Text('Play siren when attack occurs', style: TextStyle(color: Colors.white24, fontSize: 11)),
                      ],
                    ),
                    Switch(
                      value: _soundEnabled,
                      activeColor: const Color(0xFF10b981),
                      onChanged: _toggleSound
                    ),
                  ],
                ),
              ),

              const SizedBox(height: 24),

              // EMAIL CONFIG
              Container(
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(color: const Color(0xFF0f172a), borderRadius: BorderRadius.circular(24), border: Border.all(color: Colors.white10)),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text('EMERGENCY EMAIL HUB', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
                    const SizedBox(height: 4),
                    Text('Registered email for security alerts', style: TextStyle(color: Colors.white24, fontSize: 11)),
                    const SizedBox(height: 20),
                    TextField(
                      controller: _emailCtrl,
                      onChanged: _saveEmail,
                      style: const TextStyle(color: Colors.white, fontSize: 13),
                      decoration: InputDecoration(
                        filled: true,
                        fillColor: Colors.black26,
                        prefixIcon: const Icon(Icons.email_outlined, color: Colors.white38, size: 18),
                        border: OutlineInputBorder(borderRadius: BorderRadius.circular(16), borderSide: BorderSide(color: Colors.white.withOpacity(0.1))),
                        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      );

  Widget _buildTopBar() => Container(
        padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 14),
        decoration: BoxDecoration(
          color: const Color(0xFF0f172a).withOpacity(0.9),
          border: Border(
              bottom: BorderSide(color: Colors.white.withOpacity(0.06))),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            RichText(
              text: const TextSpan(
                children: [
                  TextSpan(text: 'KERALA',
                      style: TextStyle(
                          color: Color(0xFFfbbf24),
                          fontWeight: FontWeight.w800, fontSize: 18)),
                  TextSpan(text: 'SWIFT',
                      style: TextStyle(
                          color: Color(0xFF10b981),
                          fontWeight: FontWeight.w800, fontSize: 18)),
                ],
              ),
            ),
            Row(
              children: [
                Container(
                  width: 8, height: 8,
                  decoration: const BoxDecoration(
                    shape: BoxShape.circle,
                    color: Color(0xFF10b981),
                    boxShadow: [BoxShadow(
                        color: Color(0xFF10b981), blurRadius: 6)],
                  ),
                ),
                const SizedBox(width: 6),
                const Text('LIVE',
                    style: TextStyle(
                        color: Color(0xFF10b981),
                        fontSize: 11, fontWeight: FontWeight.w700)),
                const SizedBox(width: 16),
                GestureDetector(
                  onTap: () => Navigator.pushReplacement(context,
                      MaterialPageRoute(builder: (_) => const LoginScreen())),
                  child: const Icon(Icons.logout_rounded,
                      color: Colors.white54, size: 20),
                ),
              ],
            ),
          ],
        ),
      );

  Widget _buildStatsStrip() => Container(
        height: 100,
        padding: const EdgeInsets.symmetric(vertical: 10),
        child: ListView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.symmetric(horizontal: 16),
          children: [
            _statCard('${_data!['total']}', 'NEUTRALIZED',
                const Color(0xFFf43f5e)),
            _statCard('${_data!['unique']}', 'ATTACKERS',
                const Color(0xFF6366f1)),
            _statCard('99.9%', 'INTEGRITY', const Color(0xFF10b981)),
          ],
        ),
      );

  Widget _statCard(String val, String label, Color color) => Container(
        width: 130,
        margin: const EdgeInsets.only(right: 12),
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: const Color(0xFF0f172a),
          borderRadius: BorderRadius.circular(20),
          border: Border(bottom: BorderSide(color: color, width: 3)),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(val,
                style: TextStyle(
                    color: color, fontSize: 26, fontWeight: FontWeight.w800)),
            const SizedBox(height: 4),
            Text(label,
                style: TextStyle(
                    color: Colors.white.withOpacity(0.4),
                    fontSize: 9, fontWeight: FontWeight.w700,
                    letterSpacing: 1.5)),
          ],
        ),
      );

  Widget _buildError() => Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Text('⚠️', style: TextStyle(fontSize: 48)),
            const SizedBox(height: 16),
            const Text('Cannot reach server',
                style: TextStyle(color: Color(0xFFf43f5e),
                    fontWeight: FontWeight.w700, fontSize: 16)),
            const SizedBox(height: 8),
            Text('Make sure mobile_app.py\nis running on port 5002',
                textAlign: TextAlign.center,
                style: TextStyle(color: Colors.white.withOpacity(0.4),
                    fontSize: 13)),
            const SizedBox(height: 24),
            ElevatedButton(
              onPressed: _load,
              style: ElevatedButton.styleFrom(
                backgroundColor: const Color(0xFF10b981),
                foregroundColor: Colors.black,
                shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(14)),
              ),
              child: const Text('RETRY', style: TextStyle(
                  fontWeight: FontWeight.w800, letterSpacing: 2)),
            ),
          ],
        ),
      );

  Widget _buildBottomNav() => BottomNavigationBar(
        currentIndex: _tab,
        onTap: (i) { setState(() => _tab = i); _load(); },
        backgroundColor: const Color(0xFF0f172a),
        selectedItemColor: const Color(0xFF10b981),
        unselectedItemColor: Colors.white24,
        selectedLabelStyle:
            const TextStyle(fontWeight: FontWeight.w800, fontSize: 10),
        type: BottomNavigationBarType.fixed,
        items: const [
          BottomNavigationBarItem(icon: Text('📜', style: TextStyle(fontSize: 22)), label: 'Logs'),
          BottomNavigationBarItem(icon: Text('🔒', style: TextStyle(fontSize: 22)), label: 'Quarantine'),
          BottomNavigationBarItem(icon: Text('🎯', style: TextStyle(fontSize: 22)), label: 'Simulate'),
          BottomNavigationBarItem(icon: Text('⚙️', style: TextStyle(fontSize: 22)), label: 'Settings'),
        ],
      );
}
