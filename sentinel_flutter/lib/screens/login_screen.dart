import 'package:flutter/material.dart';
import 'package:local_auth/local_auth.dart';
import '../services/api_service.dart';
import 'dashboard_screen.dart';

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen>
    with SingleTickerProviderStateMixin {
  final _idCtrl = TextEditingController();
  final _pwCtrl = TextEditingController();
  final LocalAuthentication _auth = LocalAuthentication();
  bool _loading = false;
  String _error = '';
  late AnimationController _pulse;
  late Animation<double> _scale;

  @override
  void initState() {
    super.initState();
    _pulse = AnimationController(
      vsync: this,
      duration: const Duration(seconds: 2),
    )..repeat(reverse: true);
    _scale = Tween(begin: 1.0, end: 1.08).animate(
      CurvedAnimation(parent: _pulse, curve: Curves.easeInOut),
    );
  }

  @override
  void dispose() {
    _pulse.dispose();
    super.dispose();
  }

  Future<void> _login() async {
    setState(() { _loading = true; _error = ''; });
    final ok = await ApiService.login(_idCtrl.text.trim(), _pwCtrl.text.trim());
    setState(() => _loading = false);
    if (ok && mounted) {
      _goToDashboard();
    } else {
      setState(() => _error = 'Invalid credentials or server unreachable.');
    }
  }

  Future<void> _biometricLogin() async {
    try {
      final bool canAuthenticateWithBiometrics = await _auth.canCheckBiometrics;
      final bool canAuthenticate = canAuthenticateWithBiometrics || await _auth.isDeviceSupported();

      if (!canAuthenticate) {
        setState(() => _error = 'Biometrics not available on this device.');
        return;
      }

      final bool didAuthenticate = await _auth.authenticate(
        localizedReason: 'Please authenticate to access Takedown AI Sentinel',
        options: const AuthenticationOptions(stickyAuth: true),
      );

      if (didAuthenticate && mounted) {
        _goToDashboard();
      }
    } catch (e) {
      setState(() => _error = 'Biometric error: $e');
    }
  }

  void _goToDashboard() {
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(builder: (_) => const DashboardScreen()),
    );
  }

  @override
  Widget build(BuildContext context) {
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
          child: Center(
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(32),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  // Shield pulse animation
                  ScaleTransition(
                    scale: _scale,
                    child: Container(
                      width: 110, height: 110,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        border: Border.all(
                            color: const Color(0xFF10b981).withOpacity(0.4),
                            width: 2),
                        color: const Color(0xFF10b981).withOpacity(0.07),
                      ),
                      child: const Center(
                        child: Text('🛡️', style: TextStyle(fontSize: 52)),
                      ),
                    ),
                  ),
                  const SizedBox(height: 28),
                  Text('SOVEREIGN SENTINEL',
                      style: TextStyle(
                          fontFamily: 'Outfit',
                          fontSize: 22,
                          fontWeight: FontWeight.w800,
                          color: const Color(0xFFfbbf24),
                          letterSpacing: 3)),
                  const SizedBox(height: 6),
                  Text('Kerala Swift x Takedown AI',
                      style: TextStyle(
                          color: Colors.white.withOpacity(0.35),
                          fontSize: 12,
                          letterSpacing: 2)),
                  const SizedBox(height: 48),

                  // Card
                  Container(
                    padding: const EdgeInsets.all(28),
                    decoration: BoxDecoration(
                      color: const Color(0xFF0f172a),
                      borderRadius: BorderRadius.circular(28),
                      border: Border.all(
                          color: Colors.white.withOpacity(0.07)),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        _label('SENTINEL ID'),
                        const SizedBox(height: 8),
                        _field(_idCtrl, 'sinan', false),
                        const SizedBox(height: 20),
                        _label('MASTER ACCESS KEY'),
                        const SizedBox(height: 8),
                        _field(_pwCtrl, '••••••••••••', true),
                        if (_error.isNotEmpty) ...[
                          const SizedBox(height: 12),
                          Text(_error,
                              style: const TextStyle(
                                  color: Color(0xFFf43f5e), fontSize: 12)),
                        ],
                        const SizedBox(height: 24),
                        SizedBox(
                          width: double.infinity,
                          child: ElevatedButton(
                            onPressed: _loading ? null : _login,
                            style: ElevatedButton.styleFrom(
                              backgroundColor: const Color(0xFFfbbf24),
                              foregroundColor: Colors.black,
                              padding: const EdgeInsets.symmetric(vertical: 18),
                              shape: RoundedRectangleBorder(
                                  borderRadius: BorderRadius.circular(16)),
                            ),
                            child: _loading
                                ? const SizedBox(
                                    height: 20, width: 20,
                                    child: CircularProgressIndicator(
                                        strokeWidth: 2, color: Colors.black))
                                : const Text('INITIALIZE CONSOLE',
                                    style: TextStyle(
                                        fontWeight: FontWeight.w800,
                                        letterSpacing: 2,
                                        fontSize: 13)),
                          ),
                        ),
                        const SizedBox(height: 20),
                        Center(
                          child: GestureDetector(
                            onTap: _biometricLogin,
                            onLongPress: _goToDashboard, // DEMO MODE BYPASS
                            child: Column(
                              children: [
                                Container(
                                  padding: const EdgeInsets.all(12),
                                  decoration: BoxDecoration(
                                    shape: BoxShape.circle,
                                    border: Border.all(color: const Color(0xFF38bdf8).withOpacity(0.3)),
                                    boxShadow: [
                                      BoxShadow(
                                        color: const Color(0xFF38bdf8).withOpacity(0.15),
                                        blurRadius: 15,
                                      )
                                    ]
                                  ),
                                  child: const Icon(Icons.fingerprint, color: Color(0xFF38bdf8), size: 40),
                                ),
                                const SizedBox(height: 8),
                                Text('BIOMETRIC UNLOCK', 
                                  style: TextStyle(color: const Color(0xFF38bdf8).withOpacity(0.6), fontSize: 9, fontWeight: FontWeight.bold, letterSpacing: 1.5))
                              ],
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _label(String t) => Text(t,
      style: TextStyle(
          color: Colors.white.withOpacity(0.4),
          fontSize: 10,
          fontWeight: FontWeight.w700,
          letterSpacing: 2));

  Widget _field(TextEditingController c, String hint, bool obscure) =>
      TextField(
        controller: c,
        obscureText: obscure,
        style: const TextStyle(color: Colors.white, fontSize: 15),
        decoration: InputDecoration(
          hintText: hint,
          hintStyle: TextStyle(color: Colors.white.withOpacity(0.2)),
          filled: true,
          fillColor: Colors.black26,
          border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(14),
              borderSide: BorderSide(color: Colors.white.withOpacity(0.08))),
          enabledBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(14),
              borderSide: BorderSide(color: Colors.white.withOpacity(0.08))),
          focusedBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(14),
              borderSide:
                  const BorderSide(color: Color(0xFF10b981), width: 1.5)),
          contentPadding:
              const EdgeInsets.symmetric(horizontal: 18, vertical: 16),
        ),
      );
}
