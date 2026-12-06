<?php
// Emails enquiry form submissions (partnership, partnership-quick, contact) on Hostinger.
// Replaces Netlify Forms. The .htaccess routes POST / here.
header('Content-Type: text/plain; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit('Method not allowed'); }
$TO = 'drathmika999@gmail.com';
$FORMS = ['partnership' => 'Brand partnership enquiry', 'partnership-quick' => 'Quick partnership enquiry', 'contact' => 'Contact message'];
$form = $_POST['form-name'] ?? '';
if (!isset($FORMS[$form])) { http_response_code(400); exit('Unknown form'); }
if (!empty($_POST['bot-field'])) { exit('OK'); } // honeypot: pretend success
$clean = function ($v) { $v = is_array($v) ? implode(', ', $v) : (string)$v; return trim(mb_substr(str_replace("\0", '', $v), 0, 5000)); };
$lines = [];
foreach ($_POST as $k => $v) {
  if (in_array($k, ['form-name', 'bot-field'], true)) continue;
  $v = $clean($v);
  if ($v === '') continue;
  $lines[] = ucfirst(str_replace(['_', '-'], ' ', preg_replace('/[^a-z0-9_-]/i', '', $k))) . ': ' . $v;
}
if (!$lines) { http_response_code(400); exit('Empty'); }
$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
$name = preg_replace('/[\r\n]+/', ' ', $clean($_POST['name'] ?? ''));
$subject = $FORMS[$form] . ($name !== '' ? ' from ' . $name : '') . ' (theglodoc.in)';
$headers = ['From: THEGLODOC website <noreply@theglodoc.in>', 'Content-Type: text/plain; charset=utf-8'];
if ($email) $headers[] = 'Reply-To: ' . $email;
$body = implode("\n", $lines) . "\n\nSent from the " . $form . " form on theglodoc.in, " . gmdate('Y-m-d H:i') . " UTC.";
$ok = mail($TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers));
if (!$ok) { http_response_code(500); exit('Mail failed'); }
exit('OK');
