import 'dart:convert';
import 'package:http/http.dart' as http;

const String baseUrl = 'http://172.21.0.248:5002';

class ApiService {
  // Login
  static Future<bool> login(String id, String password) async {
    try {
      final res = await http.post(
        Uri.parse('$baseUrl/api/login'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'id': id, 'password': password}),
      ).timeout(const Duration(seconds: 5));
      return res.statusCode == 200;
    } catch (_) {
      return false;
    }
  }

  // Stats + Logs + Quarantine
  static Future<Map<String, dynamic>?> getStats() async {
    try {
      final res = await http
          .get(Uri.parse('$baseUrl/api/stats'))
          .timeout(const Duration(seconds: 5));
      return jsonDecode(res.body);
    } catch (_) {
      return null;
    }
  }

  // Simulate attack
  static Future<bool> simulate(String payload) async {
    try {
      final res = await http.post(
        Uri.parse('$baseUrl/api/simulate'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'payload': payload}),
      ).timeout(const Duration(seconds: 5));
      return res.statusCode == 200;
    } catch (_) {
      return false;
    }
  }

  // Ban IP
  static Future<void> banIp(String ip) async {
    try {
      await http
          .post(Uri.parse('$baseUrl/api/ban/$ip'))
          .timeout(const Duration(seconds: 5));
    } catch (_) {}
  }

  // Unban IP
  static Future<void> unbanIp(String ip) async {
    try {
      await http
          .post(Uri.parse('$baseUrl/api/unban/$ip'))
          .timeout(const Duration(seconds: 5));
    } catch (_) {}
  }

  // Release all
  static Future<void> unblockAll() async {
    try {
      await http
          .post(Uri.parse('$baseUrl/api/unblock_all'))
          .timeout(const Duration(seconds: 5));
    } catch (_) {}
  }
}
