# Rectification Change-Point Dataset

Date: 2002-09-16
Range: 10:03:00 PM to 11:59:00 PM
Location/timezone inherited from config.py: Bhuj, Gujarat, India, Asia/Kolkata

Rows are emitted only when at least one tracked value changes. Trigger times are refined to the nearest second inside the sample window.

## 1-Minute Sampling

| Time | Previous Time | Next Time | D9 Asc | D10 Asc | D20 Asc | D24 Asc | D60 Asc | AK | AmK | DK | Karakamsha | Swamsha | UL | A7 | AL | Changes | Exact Trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10:03:49 PM | 10:03:00 PM | 10:04:00 PM | Capricorn | Capricorn | Sagittarius | Cancer | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 10:05:37 PM | 10:04:49 PM | 10:05:49 PM | Capricorn | Capricorn | Sagittarius | Cancer | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:06:32 PM | 10:05:37 PM | 10:06:37 PM | Capricorn | Capricorn | Sagittarius | Leo | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Cancer -> Leo | D24 Asc: Cancer -> Leo |
| 10:07:26 PM | 10:06:32 PM | 10:07:32 PM | Capricorn | Capricorn | Capricorn | Leo | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 10:09:15 PM | 10:08:26 PM | 10:09:26 PM | Capricorn | Capricorn | Capricorn | Leo | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:11:05 PM | 10:10:15 PM | 10:11:15 PM | Capricorn | Capricorn | Capricorn | Virgo | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Leo -> Virgo<br>D60 Asc: Leo -> Virgo | D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo |
| 10:12:55 PM | 10:12:05 PM | 10:13:05 PM | Capricorn | Aquarius | Aquarius | Virgo | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Capricorn -> Aquarius<br>D20 Asc: Capricorn -> Aquarius<br>D60 Asc: Virgo -> Libra | D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra |
| 10:14:08 PM | 10:13:55 PM | 10:14:55 PM | Aquarius | Aquarius | Aquarius | Virgo | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Capricorn -> Aquarius | D9 Asc: Capricorn -> Aquarius |
| 10:14:45 PM | 10:14:08 PM | 10:15:08 PM | Aquarius | Aquarius | Aquarius | Virgo | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 10:15:15 PM | 10:14:45 PM | 10:15:45 PM | Aquarius | Aquarius | Aquarius | Virgo | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Moon: Libra -> Scorpio<br>D60 Moon: Capricorn -> Aquarius | D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius |
| 10:15:40 PM | 10:15:15 PM | 10:16:15 PM | Aquarius | Aquarius | Aquarius | Libra | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Virgo -> Libra | D24 Asc: Virgo -> Libra |
| 10:16:35 PM | 10:15:40 PM | 10:16:40 PM | Aquarius | Aquarius | Aquarius | Libra | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 10:18:26 PM | 10:17:35 PM | 10:18:35 PM | Aquarius | Aquarius | Pisces | Libra | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aquarius -> Pisces<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn |
| 10:20:17 PM | 10:19:26 PM | 10:20:26 PM | Aquarius | Aquarius | Pisces | Scorpio | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Libra -> Scorpio<br>D60 Asc: Capricorn -> Aquarius | D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius |
| 10:22:09 PM | 10:21:17 PM | 10:22:17 PM | Aquarius | Aquarius | Pisces | Scorpio | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 10:24:01 PM | 10:23:09 PM | 10:24:09 PM | Aquarius | Pisces | Aries | Scorpio | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Aquarius -> Pisces<br>D20 Asc: Pisces -> Aries<br>D60 Asc: Pisces -> Aries | D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries |
| 10:24:57 PM | 10:24:01 PM | 10:25:01 PM | Aquarius | Pisces | Aries | Sagittarius | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Scorpio -> Sagittarius | D24 Asc: Scorpio -> Sagittarius |
| 10:25:53 PM | 10:24:57 PM | 10:25:57 PM | Aquarius | Pisces | Aries | Sagittarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 10:26:30 PM | 10:25:53 PM | 10:26:53 PM | Pisces | Pisces | Aries | Sagittarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Aquarius -> Pisces | D9 Asc: Aquarius -> Pisces |
| 10:27:45 PM | 10:27:30 PM | 10:28:30 PM | Pisces | Pisces | Aries | Sagittarius | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:29:38 PM | 10:28:45 PM | 10:29:45 PM | Pisces | Pisces | Taurus | Capricorn | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aries -> Taurus<br>D24 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 10:31:31 PM | 10:30:38 PM | 10:31:38 PM | Pisces | Pisces | Taurus | Capricorn | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:33:25 PM | 10:32:31 PM | 10:33:31 PM | Pisces | Pisces | Taurus | Capricorn | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 10:34:22 PM | 10:33:25 PM | 10:34:25 PM | Pisces | Pisces | Taurus | Aquarius | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Capricorn -> Aquarius | D24 Asc: Capricorn -> Aquarius |
| 10:35:19 PM | 10:34:22 PM | 10:35:22 PM | Pisces | Aries | Gemini | Aquarius | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Pisces -> Aries<br>D20 Asc: Taurus -> Gemini<br>D60 Asc: Virgo -> Libra | D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra |
| 10:37:13 PM | 10:36:19 PM | 10:37:19 PM | Pisces | Aries | Gemini | Aquarius | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 10:39:07 PM | 10:38:13 PM | 10:39:13 PM | Aries | Aries | Gemini | Pisces | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aquarius -> Pisces<br>D60 Asc: Scorpio -> Sagittarius<br>D9 Asc: Pisces -> Aries | D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries |
| 10:41:02 PM | 10:40:07 PM | 10:41:07 PM | Aries | Aries | Cancer | Pisces | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Gemini -> Cancer<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn |
| 10:42:57 PM | 10:42:02 PM | 10:43:02 PM | Aries | Aries | Cancer | Pisces | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 10:43:55 PM | 10:42:57 PM | 10:43:57 PM | Aries | Aries | Cancer | Aries | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Pisces -> Aries | D24 Asc: Pisces -> Aries |
| 10:44:53 PM | 10:43:55 PM | 10:44:55 PM | Aries | Aries | Cancer | Aries | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 10:46:48 PM | 10:45:53 PM | 10:46:53 PM | Aries | Taurus | Leo | Aries | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Aries -> Taurus<br>D20 Asc: Cancer -> Leo<br>D60 Asc: Pisces -> Aries | D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries |
| 10:48:45 PM | 10:47:48 PM | 10:48:48 PM | Aries | Taurus | Leo | Taurus | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aries -> Taurus<br>D60 Asc: Aries -> Taurus | D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus |
| 10:50:41 PM | 10:49:45 PM | 10:50:45 PM | Aries | Taurus | Leo | Taurus | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:51:59 PM | 10:51:41 PM | 10:52:41 PM | Taurus | Taurus | Leo | Taurus | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Aries -> Taurus | D9 Asc: Aries -> Taurus |
| 10:52:38 PM | 10:51:59 PM | 10:52:59 PM | Taurus | Taurus | Virgo | Taurus | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Leo -> Virgo<br>D60 Asc: Gemini -> Cancer | D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer |
| 10:53:36 PM | 10:52:38 PM | 10:53:38 PM | Taurus | Taurus | Virgo | Gemini | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Taurus -> Gemini | D24 Asc: Taurus -> Gemini |
| 10:54:35 PM | 10:53:36 PM | 10:54:36 PM | Taurus | Taurus | Virgo | Gemini | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:56:33 PM | 10:55:35 PM | 10:56:35 PM | Taurus | Taurus | Virgo | Gemini | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 10:58:30 PM | 10:57:33 PM | 10:58:33 PM | Taurus | Gemini | Libra | Cancer | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Taurus -> Gemini<br>D20 Asc: Virgo -> Libra<br>D24 Asc: Gemini -> Cancer<br>D60 Asc: Virgo -> Libra | D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra |
| 11:00:28 PM | 10:59:30 PM | 11:00:30 PM | Taurus | Gemini | Libra | Cancer | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 11:02:27 PM | 11:01:28 PM | 11:02:28 PM | Taurus | Gemini | Libra | Cancer | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:03:26 PM | 11:02:27 PM | 11:03:27 PM | Taurus | Gemini | Libra | Leo | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Cancer -> Leo | D24 Asc: Cancer -> Leo |
| 11:04:26 PM | 11:03:26 PM | 11:04:26 PM | Taurus | Gemini | Scorpio | Leo | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Libra -> Scorpio<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn |
| 11:05:05 PM | 11:04:26 PM | 11:05:26 PM | Gemini | Gemini | Scorpio | Leo | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Taurus -> Gemini | D9 Asc: Taurus -> Gemini |
| 11:06:25 PM | 11:06:05 PM | 11:07:05 PM | Gemini | Gemini | Scorpio | Leo | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:08:24 PM | 11:07:25 PM | 11:08:25 PM | Gemini | Gemini | Scorpio | Virgo | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Leo -> Virgo<br>D60 Asc: Aquarius -> Pisces | D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces |
| 11:10:24 PM | 11:09:24 PM | 11:10:24 PM | Gemini | Cancer | Sagittarius | Virgo | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Gemini -> Cancer<br>D20 Asc: Scorpio -> Sagittarius<br>D60 Asc: Pisces -> Aries | D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries |
| 11:12:24 PM | 11:11:24 PM | 11:12:24 PM | Gemini | Cancer | Sagittarius | Virgo | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 11:12:35 PM | 11:12:24 PM | 11:13:24 PM | Gemini | Cancer | Sagittarius | Virgo | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Moon: Aquarius -> Pisces | D60 Moon: Aquarius -> Pisces |
| 11:13:25 PM | 11:12:35 PM | 11:13:35 PM | Gemini | Cancer | Sagittarius | Libra | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Virgo -> Libra | D24 Asc: Virgo -> Libra |
| 11:14:25 PM | 11:13:25 PM | 11:14:25 PM | Gemini | Cancer | Sagittarius | Libra | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 11:16:26 PM | 11:16:25 PM | 11:17:25 PM | Gemini | Cancer | Capricorn | Libra | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 11:18:27 PM | 11:18:26 PM | 11:19:26 PM | Cancer | Cancer | Capricorn | Scorpio | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Libra -> Scorpio<br>D60 Asc: Cancer -> Leo<br>D9 Asc: Gemini -> Cancer | D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer |
| 11:20:28 PM | 11:20:27 PM | 11:21:27 PM | Cancer | Cancer | Capricorn | Scorpio | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 11:22:30 PM | 11:22:28 PM | 11:23:28 PM | Cancer | Leo | Aquarius | Scorpio | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Cancer -> Leo<br>D20 Asc: Capricorn -> Aquarius<br>D60 Asc: Virgo -> Libra | D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra |
| 11:23:31 PM | 11:23:30 PM | 11:24:30 PM | Cancer | Leo | Aquarius | Sagittarius | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Scorpio -> Sagittarius | D24 Asc: Scorpio -> Sagittarius |
| 11:24:32 PM | 11:24:31 PM | 11:25:31 PM | Cancer | Leo | Aquarius | Sagittarius | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 11:26:34 PM | 11:26:32 PM | 11:27:32 PM | Cancer | Leo | Aquarius | Sagittarius | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:28:37 PM | 11:28:34 PM | 11:29:34 PM | Cancer | Leo | Pisces | Capricorn | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aquarius -> Pisces<br>D24 Asc: Sagittarius -> Capricorn<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn |
| 11:30:40 PM | 11:30:37 PM | 11:31:37 PM | Cancer | Leo | Pisces | Capricorn | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:32:02 PM | 11:31:40 PM | 11:32:40 PM | Leo | Leo | Pisces | Capricorn | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Cancer -> Leo | D9 Asc: Cancer -> Leo |
| 11:32:43 PM | 11:32:02 PM | 11:33:02 PM | Leo | Leo | Pisces | Capricorn | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 11:33:45 PM | 11:33:43 PM | 11:34:43 PM | Leo | Leo | Pisces | Aquarius | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Capricorn -> Aquarius | D24 Asc: Capricorn -> Aquarius |
| 11:34:47 PM | 11:34:45 PM | 11:35:45 PM | Leo | Virgo | Aries | Aquarius | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Leo -> Virgo<br>D20 Asc: Pisces -> Aries<br>D60 Asc: Pisces -> Aries | D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries |
| 11:36:51 PM | 11:36:47 PM | 11:37:47 PM | Leo | Virgo | Aries | Aquarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 11:38:55 PM | 11:38:51 PM | 11:39:51 PM | Leo | Virgo | Aries | Pisces | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aquarius -> Pisces<br>D60 Asc: Taurus -> Gemini | D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini |
| 11:41:00 PM | 11:40:55 PM | 11:41:55 PM | Leo | Virgo | Taurus | Pisces | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aries -> Taurus<br>D60 Asc: Gemini -> Cancer | D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer |
| 11:43:04 PM | 11:43:00 PM | 11:44:00 PM | Leo | Virgo | Taurus | Pisces | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 11:44:07 PM | 11:44:04 PM | 11:45:04 PM | Leo | Virgo | Taurus | Aries | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Pisces -> Aries | D24 Asc: Pisces -> Aries |
| 11:45:10 PM | 11:45:07 PM | 11:46:07 PM | Leo | Virgo | Taurus | Aries | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 11:45:51 PM | 11:45:10 PM | 11:46:10 PM | Virgo | Virgo | Taurus | Aries | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Leo -> Virgo | D9 Asc: Leo -> Virgo |
| 11:47:15 PM | 11:46:51 PM | 11:47:51 PM | Virgo | Libra | Gemini | Aries | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Virgo -> Libra<br>D20 Asc: Taurus -> Gemini<br>D60 Asc: Virgo -> Libra | D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra |
| 11:49:21 PM | 11:49:15 PM | 11:50:15 PM | Virgo | Libra | Gemini | Taurus | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aries -> Taurus<br>D60 Asc: Libra -> Scorpio | D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio |
| 11:51:27 PM | 11:51:21 PM | 11:52:21 PM | Virgo | Libra | Gemini | Taurus | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:53:33 PM | 11:53:27 PM | 11:54:27 PM | Virgo | Libra | Cancer | Taurus | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Gemini -> Cancer<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn |
| 11:54:36 PM | 11:54:33 PM | 11:55:33 PM | Virgo | Libra | Cancer | Gemini | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Taurus -> Gemini | D24 Asc: Taurus -> Gemini |
| 11:55:40 PM | 11:55:36 PM | 11:56:36 PM | Virgo | Libra | Cancer | Gemini | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:57:46 PM | 11:57:40 PM | 11:58:40 PM | Virgo | Libra | Cancer | Gemini | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |

### Stable Zones

- 10:03:00 PM to 10:03:49 PM (49s)
- 10:03:49 PM to 10:05:37 PM (108s)
- 10:05:37 PM to 10:06:32 PM (55s)
- 10:06:32 PM to 10:07:26 PM (54s)
- 10:07:26 PM to 10:09:15 PM (109s)
- 10:09:15 PM to 10:11:05 PM (110s)
- 10:11:05 PM to 10:12:55 PM (110s)
- 10:12:55 PM to 10:14:08 PM (73s)
- 10:14:08 PM to 10:14:45 PM (37s)
- 10:14:45 PM to 10:15:15 PM (30s)
- 10:15:15 PM to 10:15:40 PM (25s)
- 10:15:40 PM to 10:16:35 PM (55s)
- 10:16:35 PM to 10:18:26 PM (111s)
- 10:18:26 PM to 10:20:17 PM (111s)
- 10:20:17 PM to 10:22:09 PM (112s)
- 10:22:09 PM to 10:24:01 PM (112s)
- 10:24:01 PM to 10:24:57 PM (56s)
- 10:24:57 PM to 10:25:53 PM (56s)
- 10:25:53 PM to 10:26:30 PM (37s)
- 10:26:30 PM to 10:27:45 PM (75s)
- 10:27:45 PM to 10:29:38 PM (113s)
- 10:29:38 PM to 10:31:31 PM (113s)
- 10:31:31 PM to 10:33:25 PM (114s)
- 10:33:25 PM to 10:34:22 PM (57s)
- 10:34:22 PM to 10:35:19 PM (57s)
- 10:35:19 PM to 10:37:13 PM (114s)
- 10:37:13 PM to 10:39:07 PM (114s)
- 10:39:07 PM to 10:41:02 PM (115s)
- 10:41:02 PM to 10:42:57 PM (115s)
- 10:42:57 PM to 10:43:55 PM (58s)
- 10:43:55 PM to 10:44:53 PM (58s)
- 10:44:53 PM to 10:46:48 PM (115s)
- 10:46:48 PM to 10:48:45 PM (117s)
- 10:48:45 PM to 10:50:41 PM (116s)
- 10:50:41 PM to 10:51:59 PM (78s)
- 10:51:59 PM to 10:52:38 PM (39s)
- 10:52:38 PM to 10:53:36 PM (58s)
- 10:53:36 PM to 10:54:35 PM (59s)
- 10:54:35 PM to 10:56:33 PM (118s)
- 10:56:33 PM to 10:58:30 PM (117s)
- 10:58:30 PM to 11:00:28 PM (118s)
- 11:00:28 PM to 11:02:27 PM (119s)
- 11:02:27 PM to 11:03:26 PM (59s)
- 11:03:26 PM to 11:04:26 PM (60s)
- 11:04:26 PM to 11:05:05 PM (39s)
- 11:05:05 PM to 11:06:25 PM (80s)
- 11:06:25 PM to 11:08:24 PM (119s)
- 11:08:24 PM to 11:10:24 PM (120s)
- 11:10:24 PM to 11:12:24 PM (120s)
- 11:12:24 PM to 11:12:35 PM (11s)
- 11:12:35 PM to 11:13:25 PM (50s)
- 11:13:25 PM to 11:14:25 PM (60s)
- 11:14:25 PM to 11:16:26 PM (121s)
- 11:16:26 PM to 11:18:27 PM (121s)
- 11:18:27 PM to 11:20:28 PM (121s)
- 11:20:28 PM to 11:22:30 PM (122s)
- 11:22:30 PM to 11:23:31 PM (61s)
- 11:23:31 PM to 11:24:32 PM (61s)
- 11:24:32 PM to 11:26:34 PM (122s)
- 11:26:34 PM to 11:28:37 PM (123s)
- 11:28:37 PM to 11:30:40 PM (123s)
- 11:30:40 PM to 11:32:02 PM (82s)
- 11:32:02 PM to 11:32:43 PM (41s)
- 11:32:43 PM to 11:33:45 PM (62s)
- 11:33:45 PM to 11:34:47 PM (62s)
- 11:34:47 PM to 11:36:51 PM (124s)
- 11:36:51 PM to 11:38:55 PM (124s)
- 11:38:55 PM to 11:41:00 PM (125s)
- 11:41:00 PM to 11:43:04 PM (124s)
- 11:43:04 PM to 11:44:07 PM (63s)
- 11:44:07 PM to 11:45:10 PM (63s)
- 11:45:10 PM to 11:45:51 PM (41s)
- 11:45:51 PM to 11:47:15 PM (84s)
- 11:47:15 PM to 11:49:21 PM (126s)
- 11:49:21 PM to 11:51:27 PM (126s)
- 11:51:27 PM to 11:53:33 PM (126s)
- 11:53:33 PM to 11:54:36 PM (63s)
- 11:54:36 PM to 11:55:40 PM (64s)
- 11:55:40 PM to 11:57:46 PM (126s)
- 11:57:46 PM to 11:59:00 PM (74s)

### Sensitive Zones

- 10:07:26 PM (2 changes): D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 10:11:05 PM (2 changes): D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo
- 10:12:55 PM (3 changes): D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
- 10:15:15 PM (2 changes): D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius
- 10:18:26 PM (2 changes): D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn
- 10:20:17 PM (2 changes): D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius
- 10:24:01 PM (3 changes): D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
- 10:29:38 PM (3 changes): D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 10:35:19 PM (3 changes): D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
- 10:39:07 PM (3 changes): D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries
- 10:41:02 PM (2 changes): D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
- 10:46:48 PM (3 changes): D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries
- 10:48:45 PM (2 changes): D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus
- 10:52:38 PM (2 changes): D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer
- 10:58:30 PM (4 changes): D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra
- 11:04:26 PM (2 changes): D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn
- 11:08:24 PM (2 changes): D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces
- 11:10:24 PM (3 changes): D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries
- 11:16:26 PM (2 changes): D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 11:18:27 PM (3 changes): D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer
- 11:22:30 PM (3 changes): D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
- 11:28:37 PM (3 changes): D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn
- 11:34:47 PM (3 changes): D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
- 11:38:55 PM (2 changes): D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini
- 11:41:00 PM (2 changes): D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer
- 11:47:15 PM (3 changes): D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
- 11:49:21 PM (2 changes): D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio
- 11:53:33 PM (2 changes): D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn

### Rectification Priority Zones

1. 10:39:07 PM [10:38:13 PM to 10:39:13 PM] score=55 hits=D9, D24, D60: D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries
2. 11:18:27 PM [11:18:26 PM to 11:19:26 PM] score=55 hits=D9, D24, D60: D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer
3. 10:58:30 PM [10:57:33 PM to 10:58:33 PM] score=50 hits=D10, D20, D24, D60: D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra
4. 10:12:55 PM [10:12:05 PM to 10:13:05 PM] score=40 hits=D10, D20, D60: D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
5. 10:24:01 PM [10:23:09 PM to 10:24:09 PM] score=40 hits=D10, D20, D60: D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
6. 10:29:38 PM [10:28:45 PM to 10:29:45 PM] score=40 hits=D20, D24, D60: D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
7. 10:35:19 PM [10:34:22 PM to 10:35:22 PM] score=40 hits=D10, D20, D60: D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
8. 10:46:48 PM [10:45:53 PM to 10:46:53 PM] score=40 hits=D10, D20, D60: D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries
9. 11:10:24 PM [11:09:24 PM to 11:10:24 PM] score=40 hits=D10, D20, D60: D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries
10. 11:22:30 PM [11:22:28 PM to 11:23:28 PM] score=40 hits=D10, D20, D60: D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
11. 11:28:37 PM [11:28:34 PM to 11:29:34 PM] score=40 hits=D20, D24, D60: D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn
12. 11:34:47 PM [11:34:45 PM to 11:35:45 PM] score=40 hits=D10, D20, D60: D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
13. 11:47:15 PM [11:46:51 PM to 11:47:51 PM] score=40 hits=D10, D20, D60: D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
14. 10:07:26 PM [10:06:32 PM to 10:07:32 PM] score=30 hits=D20, D60: D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
15. 10:11:05 PM [10:10:15 PM to 10:11:15 PM] score=30 hits=D24, D60: D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo
16. 10:15:15 PM [10:14:45 PM to 10:15:45 PM] score=30 hits=D24, D60: D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius
17. 10:18:26 PM [10:17:35 PM to 10:18:35 PM] score=30 hits=D20, D60: D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn
18. 10:20:17 PM [10:19:26 PM to 10:20:26 PM] score=30 hits=D24, D60: D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius
19. 10:41:02 PM [10:40:07 PM to 10:41:07 PM] score=30 hits=D20, D60: D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
20. 10:48:45 PM [10:47:48 PM to 10:48:48 PM] score=30 hits=D24, D60: D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus
21. 10:52:38 PM [10:51:59 PM to 10:52:59 PM] score=30 hits=D20, D60: D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer
22. 11:04:26 PM [11:03:26 PM to 11:04:26 PM] score=30 hits=D20, D60: D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn
23. 11:08:24 PM [11:07:25 PM to 11:08:25 PM] score=30 hits=D24, D60: D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces
24. 11:16:26 PM [11:16:25 PM to 11:17:25 PM] score=30 hits=D20, D60: D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
25. 11:38:55 PM [11:38:51 PM to 11:39:51 PM] score=30 hits=D24, D60: D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini
26. 11:41:00 PM [11:40:55 PM to 11:41:55 PM] score=30 hits=D20, D60: D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer
27. 11:49:21 PM [11:49:15 PM to 11:50:15 PM] score=30 hits=D24, D60: D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio
28. 11:53:33 PM [11:53:27 PM to 11:54:27 PM] score=30 hits=D20, D60: D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
29. 10:14:08 PM [10:13:55 PM to 10:14:55 PM] score=25 hits=D9: D9 Asc: Capricorn -> Aquarius
30. 10:26:30 PM [10:25:53 PM to 10:26:53 PM] score=25 hits=D9: D9 Asc: Aquarius -> Pisces
31. 10:51:59 PM [10:51:41 PM to 10:52:41 PM] score=25 hits=D9: D9 Asc: Aries -> Taurus
32. 11:05:05 PM [11:04:26 PM to 11:05:26 PM] score=25 hits=D9: D9 Asc: Taurus -> Gemini
33. 11:32:02 PM [11:31:40 PM to 11:32:40 PM] score=25 hits=D9: D9 Asc: Cancer -> Leo
34. 11:45:51 PM [11:45:10 PM to 11:46:10 PM] score=25 hits=D9: D9 Asc: Leo -> Virgo
35. 10:03:49 PM [10:03:00 PM to 10:04:00 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
36. 10:05:37 PM [10:04:49 PM to 10:05:49 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
37. 10:09:15 PM [10:08:26 PM to 10:09:26 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
38. 10:14:45 PM [10:14:08 PM to 10:15:08 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
39. 10:16:35 PM [10:15:40 PM to 10:16:40 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
40. 10:22:09 PM [10:21:17 PM to 10:22:17 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
41. 10:25:53 PM [10:24:57 PM to 10:25:57 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
42. 10:27:45 PM [10:27:30 PM to 10:28:30 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
43. 10:31:31 PM [10:30:38 PM to 10:31:38 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
44. 10:33:25 PM [10:32:31 PM to 10:33:31 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
45. 10:37:13 PM [10:36:19 PM to 10:37:19 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
46. 10:42:57 PM [10:42:02 PM to 10:43:02 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
47. 10:44:53 PM [10:43:55 PM to 10:44:55 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
48. 10:50:41 PM [10:49:45 PM to 10:50:45 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
49. 10:54:35 PM [10:53:36 PM to 10:54:36 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
50. 10:56:33 PM [10:55:35 PM to 10:56:35 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
51. 11:00:28 PM [10:59:30 PM to 11:00:30 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
52. 11:02:27 PM [11:01:28 PM to 11:02:28 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
53. 11:06:25 PM [11:06:05 PM to 11:07:05 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
54. 11:12:24 PM [11:11:24 PM to 11:12:24 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
55. 11:12:35 PM [11:12:24 PM to 11:13:24 PM] score=20 hits=D60: D60 Moon: Aquarius -> Pisces
56. 11:14:25 PM [11:13:25 PM to 11:14:25 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
57. 11:20:28 PM [11:20:27 PM to 11:21:27 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
58. 11:24:32 PM [11:24:31 PM to 11:25:31 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
59. 11:26:34 PM [11:26:32 PM to 11:27:32 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
60. 11:30:40 PM [11:30:37 PM to 11:31:37 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
61. 11:32:43 PM [11:32:02 PM to 11:33:02 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
62. 11:36:51 PM [11:36:47 PM to 11:37:47 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
63. 11:43:04 PM [11:43:00 PM to 11:44:00 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
64. 11:45:10 PM [11:45:07 PM to 11:46:07 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
65. 11:51:27 PM [11:51:21 PM to 11:52:21 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
66. 11:55:40 PM [11:55:36 PM to 11:56:36 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
67. 11:57:46 PM [11:57:40 PM to 11:58:40 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
68. 10:06:32 PM [10:05:37 PM to 10:06:37 PM] score=10 hits=D24: D24 Asc: Cancer -> Leo
69. 10:15:40 PM [10:15:15 PM to 10:16:15 PM] score=10 hits=D24: D24 Asc: Virgo -> Libra
70. 10:24:57 PM [10:24:01 PM to 10:25:01 PM] score=10 hits=D24: D24 Asc: Scorpio -> Sagittarius
71. 10:34:22 PM [10:33:25 PM to 10:34:25 PM] score=10 hits=D24: D24 Asc: Capricorn -> Aquarius
72. 10:43:55 PM [10:42:57 PM to 10:43:57 PM] score=10 hits=D24: D24 Asc: Pisces -> Aries
73. 10:53:36 PM [10:52:38 PM to 10:53:38 PM] score=10 hits=D24: D24 Asc: Taurus -> Gemini
74. 11:03:26 PM [11:02:27 PM to 11:03:27 PM] score=10 hits=D24: D24 Asc: Cancer -> Leo
75. 11:13:25 PM [11:12:35 PM to 11:13:35 PM] score=10 hits=D24: D24 Asc: Virgo -> Libra
76. 11:23:31 PM [11:23:30 PM to 11:24:30 PM] score=10 hits=D24: D24 Asc: Scorpio -> Sagittarius
77. 11:33:45 PM [11:33:43 PM to 11:34:43 PM] score=10 hits=D24: D24 Asc: Capricorn -> Aquarius
78. 11:44:07 PM [11:44:04 PM to 11:45:04 PM] score=10 hits=D24: D24 Asc: Pisces -> Aries
79. 11:54:36 PM [11:54:33 PM to 11:55:33 PM] score=10 hits=D24: D24 Asc: Taurus -> Gemini

## 30-Second Sampling

| Time | Previous Time | Next Time | D9 Asc | D10 Asc | D20 Asc | D24 Asc | D60 Asc | AK | AmK | DK | Karakamsha | Swamsha | UL | A7 | AL | Changes | Exact Trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10:03:49 PM | 10:03:30 PM | 10:04:00 PM | Capricorn | Capricorn | Sagittarius | Cancer | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 10:05:37 PM | 10:05:19 PM | 10:05:49 PM | Capricorn | Capricorn | Sagittarius | Cancer | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:06:32 PM | 10:06:07 PM | 10:06:37 PM | Capricorn | Capricorn | Sagittarius | Leo | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Cancer -> Leo | D24 Asc: Cancer -> Leo |
| 10:07:26 PM | 10:07:02 PM | 10:07:32 PM | Capricorn | Capricorn | Capricorn | Leo | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 10:09:15 PM | 10:08:56 PM | 10:09:26 PM | Capricorn | Capricorn | Capricorn | Leo | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:11:05 PM | 10:10:45 PM | 10:11:15 PM | Capricorn | Capricorn | Capricorn | Virgo | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Leo -> Virgo<br>D60 Asc: Leo -> Virgo | D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo |
| 10:12:55 PM | 10:12:35 PM | 10:13:05 PM | Capricorn | Aquarius | Aquarius | Virgo | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Capricorn -> Aquarius<br>D20 Asc: Capricorn -> Aquarius<br>D60 Asc: Virgo -> Libra | D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra |
| 10:14:08 PM | 10:13:55 PM | 10:14:25 PM | Aquarius | Aquarius | Aquarius | Virgo | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Capricorn -> Aquarius | D9 Asc: Capricorn -> Aquarius |
| 10:14:45 PM | 10:14:38 PM | 10:15:08 PM | Aquarius | Aquarius | Aquarius | Virgo | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 10:15:15 PM | 10:14:45 PM | 10:15:15 PM | Aquarius | Aquarius | Aquarius | Virgo | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Moon: Libra -> Scorpio<br>D60 Moon: Capricorn -> Aquarius | D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius |
| 10:15:40 PM | 10:15:15 PM | 10:15:45 PM | Aquarius | Aquarius | Aquarius | Libra | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Virgo -> Libra | D24 Asc: Virgo -> Libra |
| 10:16:35 PM | 10:16:10 PM | 10:16:40 PM | Aquarius | Aquarius | Aquarius | Libra | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 10:18:26 PM | 10:18:05 PM | 10:18:35 PM | Aquarius | Aquarius | Pisces | Libra | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aquarius -> Pisces<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn |
| 10:20:17 PM | 10:19:56 PM | 10:20:26 PM | Aquarius | Aquarius | Pisces | Scorpio | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Libra -> Scorpio<br>D60 Asc: Capricorn -> Aquarius | D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius |
| 10:22:09 PM | 10:21:47 PM | 10:22:17 PM | Aquarius | Aquarius | Pisces | Scorpio | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 10:24:01 PM | 10:23:39 PM | 10:24:09 PM | Aquarius | Pisces | Aries | Scorpio | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Aquarius -> Pisces<br>D20 Asc: Pisces -> Aries<br>D60 Asc: Pisces -> Aries | D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries |
| 10:24:57 PM | 10:24:31 PM | 10:25:01 PM | Aquarius | Pisces | Aries | Sagittarius | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Scorpio -> Sagittarius | D24 Asc: Scorpio -> Sagittarius |
| 10:25:53 PM | 10:25:27 PM | 10:25:57 PM | Aquarius | Pisces | Aries | Sagittarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 10:26:30 PM | 10:26:23 PM | 10:26:53 PM | Pisces | Pisces | Aries | Sagittarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Aquarius -> Pisces | D9 Asc: Aquarius -> Pisces |
| 10:27:45 PM | 10:27:30 PM | 10:28:00 PM | Pisces | Pisces | Aries | Sagittarius | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:29:38 PM | 10:29:15 PM | 10:29:45 PM | Pisces | Pisces | Taurus | Capricorn | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aries -> Taurus<br>D24 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 10:31:31 PM | 10:31:08 PM | 10:31:38 PM | Pisces | Pisces | Taurus | Capricorn | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:33:25 PM | 10:33:01 PM | 10:33:31 PM | Pisces | Pisces | Taurus | Capricorn | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 10:34:22 PM | 10:33:55 PM | 10:34:25 PM | Pisces | Pisces | Taurus | Aquarius | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Capricorn -> Aquarius | D24 Asc: Capricorn -> Aquarius |
| 10:35:19 PM | 10:34:52 PM | 10:35:22 PM | Pisces | Aries | Gemini | Aquarius | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Pisces -> Aries<br>D20 Asc: Taurus -> Gemini<br>D60 Asc: Virgo -> Libra | D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra |
| 10:37:13 PM | 10:36:49 PM | 10:37:19 PM | Pisces | Aries | Gemini | Aquarius | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 10:39:07 PM | 10:38:43 PM | 10:39:13 PM | Aries | Aries | Gemini | Pisces | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aquarius -> Pisces<br>D60 Asc: Scorpio -> Sagittarius<br>D9 Asc: Pisces -> Aries | D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries |
| 10:41:02 PM | 10:40:37 PM | 10:41:07 PM | Aries | Aries | Cancer | Pisces | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Gemini -> Cancer<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn |
| 10:42:57 PM | 10:42:32 PM | 10:43:02 PM | Aries | Aries | Cancer | Pisces | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 10:43:55 PM | 10:43:27 PM | 10:43:57 PM | Aries | Aries | Cancer | Aries | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Pisces -> Aries | D24 Asc: Pisces -> Aries |
| 10:44:53 PM | 10:44:25 PM | 10:44:55 PM | Aries | Aries | Cancer | Aries | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 10:46:48 PM | 10:46:23 PM | 10:46:53 PM | Aries | Taurus | Leo | Aries | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Aries -> Taurus<br>D20 Asc: Cancer -> Leo<br>D60 Asc: Pisces -> Aries | D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries |
| 10:48:45 PM | 10:48:18 PM | 10:48:48 PM | Aries | Taurus | Leo | Taurus | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aries -> Taurus<br>D60 Asc: Aries -> Taurus | D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus |
| 10:50:41 PM | 10:50:15 PM | 10:50:45 PM | Aries | Taurus | Leo | Taurus | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 10:51:59 PM | 10:51:41 PM | 10:52:11 PM | Taurus | Taurus | Leo | Taurus | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Aries -> Taurus | D9 Asc: Aries -> Taurus |
| 10:52:38 PM | 10:52:29 PM | 10:52:59 PM | Taurus | Taurus | Virgo | Taurus | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Leo -> Virgo<br>D60 Asc: Gemini -> Cancer | D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer |
| 10:53:36 PM | 10:53:08 PM | 10:53:38 PM | Taurus | Taurus | Virgo | Gemini | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Taurus -> Gemini | D24 Asc: Taurus -> Gemini |
| 10:54:35 PM | 10:54:06 PM | 10:54:36 PM | Taurus | Taurus | Virgo | Gemini | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 10:56:33 PM | 10:56:05 PM | 10:56:35 PM | Taurus | Taurus | Virgo | Gemini | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 10:58:30 PM | 10:58:03 PM | 10:58:33 PM | Taurus | Gemini | Libra | Cancer | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Taurus -> Gemini<br>D20 Asc: Virgo -> Libra<br>D24 Asc: Gemini -> Cancer<br>D60 Asc: Virgo -> Libra | D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra |
| 11:00:28 PM | 11:00:00 PM | 11:00:30 PM | Taurus | Gemini | Libra | Cancer | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 11:02:27 PM | 11:01:58 PM | 11:02:28 PM | Taurus | Gemini | Libra | Cancer | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:03:26 PM | 11:02:57 PM | 11:03:27 PM | Taurus | Gemini | Libra | Leo | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Cancer -> Leo | D24 Asc: Cancer -> Leo |
| 11:04:26 PM | 11:03:56 PM | 11:04:26 PM | Taurus | Gemini | Scorpio | Leo | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Libra -> Scorpio<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn |
| 11:05:05 PM | 11:04:56 PM | 11:05:26 PM | Gemini | Gemini | Scorpio | Leo | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Taurus -> Gemini | D9 Asc: Taurus -> Gemini |
| 11:06:25 PM | 11:06:05 PM | 11:06:35 PM | Gemini | Gemini | Scorpio | Leo | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:08:24 PM | 11:07:55 PM | 11:08:25 PM | Gemini | Gemini | Scorpio | Virgo | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Leo -> Virgo<br>D60 Asc: Aquarius -> Pisces | D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces |
| 11:10:24 PM | 11:09:54 PM | 11:10:24 PM | Gemini | Cancer | Sagittarius | Virgo | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Gemini -> Cancer<br>D20 Asc: Scorpio -> Sagittarius<br>D60 Asc: Pisces -> Aries | D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries |
| 11:12:24 PM | 11:11:54 PM | 11:12:24 PM | Gemini | Cancer | Sagittarius | Virgo | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 11:12:35 PM | 11:12:24 PM | 11:12:54 PM | Gemini | Cancer | Sagittarius | Virgo | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Moon: Aquarius -> Pisces | D60 Moon: Aquarius -> Pisces |
| 11:13:25 PM | 11:13:05 PM | 11:13:35 PM | Gemini | Cancer | Sagittarius | Libra | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Virgo -> Libra | D24 Asc: Virgo -> Libra |
| 11:14:25 PM | 11:13:55 PM | 11:14:25 PM | Gemini | Cancer | Sagittarius | Libra | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Taurus -> Gemini | D60 Asc: Taurus -> Gemini |
| 11:16:26 PM | 11:16:25 PM | 11:16:55 PM | Gemini | Cancer | Capricorn | Libra | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Sagittarius -> Capricorn<br>D60 Asc: Gemini -> Cancer | D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer |
| 11:18:27 PM | 11:18:26 PM | 11:18:56 PM | Cancer | Cancer | Capricorn | Scorpio | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Libra -> Scorpio<br>D60 Asc: Cancer -> Leo<br>D9 Asc: Gemini -> Cancer | D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer |
| 11:20:28 PM | 11:20:27 PM | 11:20:57 PM | Cancer | Cancer | Capricorn | Scorpio | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 11:22:30 PM | 11:22:28 PM | 11:22:58 PM | Cancer | Leo | Aquarius | Scorpio | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Cancer -> Leo<br>D20 Asc: Capricorn -> Aquarius<br>D60 Asc: Virgo -> Libra | D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra |
| 11:23:31 PM | 11:23:30 PM | 11:24:00 PM | Cancer | Leo | Aquarius | Sagittarius | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Scorpio -> Sagittarius | D24 Asc: Scorpio -> Sagittarius |
| 11:24:32 PM | 11:24:31 PM | 11:25:01 PM | Cancer | Leo | Aquarius | Sagittarius | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Libra -> Scorpio | D60 Asc: Libra -> Scorpio |
| 11:26:34 PM | 11:26:32 PM | 11:27:02 PM | Cancer | Leo | Aquarius | Sagittarius | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:28:37 PM | 11:28:34 PM | 11:29:04 PM | Cancer | Leo | Pisces | Capricorn | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aquarius -> Pisces<br>D24 Asc: Sagittarius -> Capricorn<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn |
| 11:30:40 PM | 11:30:37 PM | 11:31:07 PM | Cancer | Leo | Pisces | Capricorn | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:32:02 PM | 11:31:40 PM | 11:32:10 PM | Leo | Leo | Pisces | Capricorn | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Cancer -> Leo | D9 Asc: Cancer -> Leo |
| 11:32:43 PM | 11:32:32 PM | 11:33:02 PM | Leo | Leo | Pisces | Capricorn | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |
| 11:33:45 PM | 11:33:43 PM | 11:34:13 PM | Leo | Leo | Pisces | Aquarius | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Capricorn -> Aquarius | D24 Asc: Capricorn -> Aquarius |
| 11:34:47 PM | 11:34:45 PM | 11:35:15 PM | Leo | Virgo | Aries | Aquarius | Aries | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Leo -> Virgo<br>D20 Asc: Pisces -> Aries<br>D60 Asc: Pisces -> Aries | D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries |
| 11:36:51 PM | 11:36:47 PM | 11:37:17 PM | Leo | Virgo | Aries | Aquarius | Taurus | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aries -> Taurus | D60 Asc: Aries -> Taurus |
| 11:38:55 PM | 11:38:51 PM | 11:39:21 PM | Leo | Virgo | Aries | Pisces | Gemini | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aquarius -> Pisces<br>D60 Asc: Taurus -> Gemini | D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini |
| 11:41:00 PM | 11:40:55 PM | 11:41:25 PM | Leo | Virgo | Taurus | Pisces | Cancer | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Aries -> Taurus<br>D60 Asc: Gemini -> Cancer | D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer |
| 11:43:04 PM | 11:43:00 PM | 11:43:30 PM | Leo | Virgo | Taurus | Pisces | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Cancer -> Leo | D60 Asc: Cancer -> Leo |
| 11:44:07 PM | 11:44:04 PM | 11:44:34 PM | Leo | Virgo | Taurus | Aries | Leo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Pisces -> Aries | D24 Asc: Pisces -> Aries |
| 11:45:10 PM | 11:45:07 PM | 11:45:37 PM | Leo | Virgo | Taurus | Aries | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Leo -> Virgo | D60 Asc: Leo -> Virgo |
| 11:45:51 PM | 11:45:40 PM | 11:46:10 PM | Virgo | Virgo | Taurus | Aries | Virgo | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D9 Asc: Leo -> Virgo | D9 Asc: Leo -> Virgo |
| 11:47:15 PM | 11:46:51 PM | 11:47:21 PM | Virgo | Libra | Gemini | Aries | Libra | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D10 Asc: Virgo -> Libra<br>D20 Asc: Taurus -> Gemini<br>D60 Asc: Virgo -> Libra | D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra |
| 11:49:21 PM | 11:49:15 PM | 11:49:45 PM | Virgo | Libra | Gemini | Taurus | Scorpio | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Aries -> Taurus<br>D60 Asc: Libra -> Scorpio | D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio |
| 11:51:27 PM | 11:51:21 PM | 11:51:51 PM | Virgo | Libra | Gemini | Taurus | Sagittarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Scorpio -> Sagittarius | D60 Asc: Scorpio -> Sagittarius |
| 11:53:33 PM | 11:53:27 PM | 11:53:57 PM | Virgo | Libra | Cancer | Taurus | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D20 Asc: Gemini -> Cancer<br>D60 Asc: Sagittarius -> Capricorn | D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn |
| 11:54:36 PM | 11:54:33 PM | 11:55:03 PM | Virgo | Libra | Cancer | Gemini | Capricorn | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D24 Asc: Taurus -> Gemini | D24 Asc: Taurus -> Gemini |
| 11:55:40 PM | 11:55:36 PM | 11:56:06 PM | Virgo | Libra | Cancer | Gemini | Aquarius | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Capricorn -> Aquarius | D60 Asc: Capricorn -> Aquarius |
| 11:57:46 PM | 11:57:40 PM | 11:58:10 PM | Virgo | Libra | Cancer | Gemini | Pisces | Sun | Mercury | Saturn | Sagittarius | Sagittarius | Sagittarius | Aquarius | Pisces | D60 Asc: Aquarius -> Pisces | D60 Asc: Aquarius -> Pisces |

### Stable Zones

- 10:03:00 PM to 10:03:49 PM (49s)
- 10:03:49 PM to 10:05:37 PM (108s)
- 10:05:37 PM to 10:06:32 PM (55s)
- 10:06:32 PM to 10:07:26 PM (54s)
- 10:07:26 PM to 10:09:15 PM (109s)
- 10:09:15 PM to 10:11:05 PM (110s)
- 10:11:05 PM to 10:12:55 PM (110s)
- 10:12:55 PM to 10:14:08 PM (73s)
- 10:14:08 PM to 10:14:45 PM (37s)
- 10:14:45 PM to 10:15:15 PM (30s)
- 10:15:15 PM to 10:15:40 PM (25s)
- 10:15:40 PM to 10:16:35 PM (55s)
- 10:16:35 PM to 10:18:26 PM (111s)
- 10:18:26 PM to 10:20:17 PM (111s)
- 10:20:17 PM to 10:22:09 PM (112s)
- 10:22:09 PM to 10:24:01 PM (112s)
- 10:24:01 PM to 10:24:57 PM (56s)
- 10:24:57 PM to 10:25:53 PM (56s)
- 10:25:53 PM to 10:26:30 PM (37s)
- 10:26:30 PM to 10:27:45 PM (75s)
- 10:27:45 PM to 10:29:38 PM (113s)
- 10:29:38 PM to 10:31:31 PM (113s)
- 10:31:31 PM to 10:33:25 PM (114s)
- 10:33:25 PM to 10:34:22 PM (57s)
- 10:34:22 PM to 10:35:19 PM (57s)
- 10:35:19 PM to 10:37:13 PM (114s)
- 10:37:13 PM to 10:39:07 PM (114s)
- 10:39:07 PM to 10:41:02 PM (115s)
- 10:41:02 PM to 10:42:57 PM (115s)
- 10:42:57 PM to 10:43:55 PM (58s)
- 10:43:55 PM to 10:44:53 PM (58s)
- 10:44:53 PM to 10:46:48 PM (115s)
- 10:46:48 PM to 10:48:45 PM (117s)
- 10:48:45 PM to 10:50:41 PM (116s)
- 10:50:41 PM to 10:51:59 PM (78s)
- 10:51:59 PM to 10:52:38 PM (39s)
- 10:52:38 PM to 10:53:36 PM (58s)
- 10:53:36 PM to 10:54:35 PM (59s)
- 10:54:35 PM to 10:56:33 PM (118s)
- 10:56:33 PM to 10:58:30 PM (117s)
- 10:58:30 PM to 11:00:28 PM (118s)
- 11:00:28 PM to 11:02:27 PM (119s)
- 11:02:27 PM to 11:03:26 PM (59s)
- 11:03:26 PM to 11:04:26 PM (60s)
- 11:04:26 PM to 11:05:05 PM (39s)
- 11:05:05 PM to 11:06:25 PM (80s)
- 11:06:25 PM to 11:08:24 PM (119s)
- 11:08:24 PM to 11:10:24 PM (120s)
- 11:10:24 PM to 11:12:24 PM (120s)
- 11:12:24 PM to 11:12:35 PM (11s)
- 11:12:35 PM to 11:13:25 PM (50s)
- 11:13:25 PM to 11:14:25 PM (60s)
- 11:14:25 PM to 11:16:26 PM (121s)
- 11:16:26 PM to 11:18:27 PM (121s)
- 11:18:27 PM to 11:20:28 PM (121s)
- 11:20:28 PM to 11:22:30 PM (122s)
- 11:22:30 PM to 11:23:31 PM (61s)
- 11:23:31 PM to 11:24:32 PM (61s)
- 11:24:32 PM to 11:26:34 PM (122s)
- 11:26:34 PM to 11:28:37 PM (123s)
- 11:28:37 PM to 11:30:40 PM (123s)
- 11:30:40 PM to 11:32:02 PM (82s)
- 11:32:02 PM to 11:32:43 PM (41s)
- 11:32:43 PM to 11:33:45 PM (62s)
- 11:33:45 PM to 11:34:47 PM (62s)
- 11:34:47 PM to 11:36:51 PM (124s)
- 11:36:51 PM to 11:38:55 PM (124s)
- 11:38:55 PM to 11:41:00 PM (125s)
- 11:41:00 PM to 11:43:04 PM (124s)
- 11:43:04 PM to 11:44:07 PM (63s)
- 11:44:07 PM to 11:45:10 PM (63s)
- 11:45:10 PM to 11:45:51 PM (41s)
- 11:45:51 PM to 11:47:15 PM (84s)
- 11:47:15 PM to 11:49:21 PM (126s)
- 11:49:21 PM to 11:51:27 PM (126s)
- 11:51:27 PM to 11:53:33 PM (126s)
- 11:53:33 PM to 11:54:36 PM (63s)
- 11:54:36 PM to 11:55:40 PM (64s)
- 11:55:40 PM to 11:57:46 PM (126s)
- 11:57:46 PM to 11:59:00 PM (74s)

### Sensitive Zones

- 10:07:26 PM (2 changes): D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 10:11:05 PM (2 changes): D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo
- 10:12:55 PM (3 changes): D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
- 10:15:15 PM (2 changes): D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius
- 10:18:26 PM (2 changes): D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn
- 10:20:17 PM (2 changes): D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius
- 10:24:01 PM (3 changes): D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
- 10:29:38 PM (3 changes): D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 10:35:19 PM (3 changes): D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
- 10:39:07 PM (3 changes): D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries
- 10:41:02 PM (2 changes): D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
- 10:46:48 PM (3 changes): D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries
- 10:48:45 PM (2 changes): D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus
- 10:52:38 PM (2 changes): D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer
- 10:58:30 PM (4 changes): D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra
- 11:04:26 PM (2 changes): D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn
- 11:08:24 PM (2 changes): D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces
- 11:10:24 PM (3 changes): D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries
- 11:16:26 PM (2 changes): D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
- 11:18:27 PM (3 changes): D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer
- 11:22:30 PM (3 changes): D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
- 11:28:37 PM (3 changes): D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn
- 11:34:47 PM (3 changes): D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
- 11:38:55 PM (2 changes): D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini
- 11:41:00 PM (2 changes): D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer
- 11:47:15 PM (3 changes): D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
- 11:49:21 PM (2 changes): D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio
- 11:53:33 PM (2 changes): D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn

### Rectification Priority Zones

1. 10:39:07 PM [10:38:43 PM to 10:39:13 PM] score=55 hits=D9, D24, D60: D24 Asc: Aquarius -> Pisces; D60 Asc: Scorpio -> Sagittarius; D9 Asc: Pisces -> Aries
2. 11:18:27 PM [11:18:26 PM to 11:18:56 PM] score=55 hits=D9, D24, D60: D24 Asc: Libra -> Scorpio; D60 Asc: Cancer -> Leo; D9 Asc: Gemini -> Cancer
3. 10:58:30 PM [10:58:03 PM to 10:58:33 PM] score=50 hits=D10, D20, D24, D60: D10 Asc: Taurus -> Gemini; D20 Asc: Virgo -> Libra; D24 Asc: Gemini -> Cancer; D60 Asc: Virgo -> Libra
4. 10:12:55 PM [10:12:35 PM to 10:13:05 PM] score=40 hits=D10, D20, D60: D10 Asc: Capricorn -> Aquarius; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
5. 10:24:01 PM [10:23:39 PM to 10:24:09 PM] score=40 hits=D10, D20, D60: D10 Asc: Aquarius -> Pisces; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
6. 10:29:38 PM [10:29:15 PM to 10:29:45 PM] score=40 hits=D20, D24, D60: D20 Asc: Aries -> Taurus; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
7. 10:35:19 PM [10:34:52 PM to 10:35:22 PM] score=40 hits=D10, D20, D60: D10 Asc: Pisces -> Aries; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
8. 10:46:48 PM [10:46:23 PM to 10:46:53 PM] score=40 hits=D10, D20, D60: D10 Asc: Aries -> Taurus; D20 Asc: Cancer -> Leo; D60 Asc: Pisces -> Aries
9. 11:10:24 PM [11:09:54 PM to 11:10:24 PM] score=40 hits=D10, D20, D60: D10 Asc: Gemini -> Cancer; D20 Asc: Scorpio -> Sagittarius; D60 Asc: Pisces -> Aries
10. 11:22:30 PM [11:22:28 PM to 11:22:58 PM] score=40 hits=D10, D20, D60: D10 Asc: Cancer -> Leo; D20 Asc: Capricorn -> Aquarius; D60 Asc: Virgo -> Libra
11. 11:28:37 PM [11:28:34 PM to 11:29:04 PM] score=40 hits=D20, D24, D60: D20 Asc: Aquarius -> Pisces; D24 Asc: Sagittarius -> Capricorn; D60 Asc: Sagittarius -> Capricorn
12. 11:34:47 PM [11:34:45 PM to 11:35:15 PM] score=40 hits=D10, D20, D60: D10 Asc: Leo -> Virgo; D20 Asc: Pisces -> Aries; D60 Asc: Pisces -> Aries
13. 11:47:15 PM [11:46:51 PM to 11:47:21 PM] score=40 hits=D10, D20, D60: D10 Asc: Virgo -> Libra; D20 Asc: Taurus -> Gemini; D60 Asc: Virgo -> Libra
14. 10:07:26 PM [10:07:02 PM to 10:07:32 PM] score=30 hits=D20, D60: D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
15. 10:11:05 PM [10:10:45 PM to 10:11:15 PM] score=30 hits=D24, D60: D24 Asc: Leo -> Virgo; D60 Asc: Leo -> Virgo
16. 10:15:15 PM [10:14:45 PM to 10:15:15 PM] score=30 hits=D24, D60: D24 Moon: Libra -> Scorpio; D60 Moon: Capricorn -> Aquarius
17. 10:18:26 PM [10:18:05 PM to 10:18:35 PM] score=30 hits=D20, D60: D20 Asc: Aquarius -> Pisces; D60 Asc: Sagittarius -> Capricorn
18. 10:20:17 PM [10:19:56 PM to 10:20:26 PM] score=30 hits=D24, D60: D24 Asc: Libra -> Scorpio; D60 Asc: Capricorn -> Aquarius
19. 10:41:02 PM [10:40:37 PM to 10:41:07 PM] score=30 hits=D20, D60: D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
20. 10:48:45 PM [10:48:18 PM to 10:48:48 PM] score=30 hits=D24, D60: D24 Asc: Aries -> Taurus; D60 Asc: Aries -> Taurus
21. 10:52:38 PM [10:52:29 PM to 10:52:59 PM] score=30 hits=D20, D60: D20 Asc: Leo -> Virgo; D60 Asc: Gemini -> Cancer
22. 11:04:26 PM [11:03:56 PM to 11:04:26 PM] score=30 hits=D20, D60: D20 Asc: Libra -> Scorpio; D60 Asc: Sagittarius -> Capricorn
23. 11:08:24 PM [11:07:55 PM to 11:08:25 PM] score=30 hits=D24, D60: D24 Asc: Leo -> Virgo; D60 Asc: Aquarius -> Pisces
24. 11:16:26 PM [11:16:25 PM to 11:16:55 PM] score=30 hits=D20, D60: D20 Asc: Sagittarius -> Capricorn; D60 Asc: Gemini -> Cancer
25. 11:38:55 PM [11:38:51 PM to 11:39:21 PM] score=30 hits=D24, D60: D24 Asc: Aquarius -> Pisces; D60 Asc: Taurus -> Gemini
26. 11:41:00 PM [11:40:55 PM to 11:41:25 PM] score=30 hits=D20, D60: D20 Asc: Aries -> Taurus; D60 Asc: Gemini -> Cancer
27. 11:49:21 PM [11:49:15 PM to 11:49:45 PM] score=30 hits=D24, D60: D24 Asc: Aries -> Taurus; D60 Asc: Libra -> Scorpio
28. 11:53:33 PM [11:53:27 PM to 11:53:57 PM] score=30 hits=D20, D60: D20 Asc: Gemini -> Cancer; D60 Asc: Sagittarius -> Capricorn
29. 10:14:08 PM [10:13:55 PM to 10:14:25 PM] score=25 hits=D9: D9 Asc: Capricorn -> Aquarius
30. 10:26:30 PM [10:26:23 PM to 10:26:53 PM] score=25 hits=D9: D9 Asc: Aquarius -> Pisces
31. 10:51:59 PM [10:51:41 PM to 10:52:11 PM] score=25 hits=D9: D9 Asc: Aries -> Taurus
32. 11:05:05 PM [11:04:56 PM to 11:05:26 PM] score=25 hits=D9: D9 Asc: Taurus -> Gemini
33. 11:32:02 PM [11:31:40 PM to 11:32:10 PM] score=25 hits=D9: D9 Asc: Cancer -> Leo
34. 11:45:51 PM [11:45:40 PM to 11:46:10 PM] score=25 hits=D9: D9 Asc: Leo -> Virgo
35. 10:03:49 PM [10:03:30 PM to 10:04:00 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
36. 10:05:37 PM [10:05:19 PM to 10:05:49 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
37. 10:09:15 PM [10:08:56 PM to 10:09:26 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
38. 10:14:45 PM [10:14:38 PM to 10:15:08 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
39. 10:16:35 PM [10:16:10 PM to 10:16:40 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
40. 10:22:09 PM [10:21:47 PM to 10:22:17 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
41. 10:25:53 PM [10:25:27 PM to 10:25:57 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
42. 10:27:45 PM [10:27:30 PM to 10:28:00 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
43. 10:31:31 PM [10:31:08 PM to 10:31:38 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
44. 10:33:25 PM [10:33:01 PM to 10:33:31 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
45. 10:37:13 PM [10:36:49 PM to 10:37:19 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
46. 10:42:57 PM [10:42:32 PM to 10:43:02 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
47. 10:44:53 PM [10:44:25 PM to 10:44:55 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
48. 10:50:41 PM [10:50:15 PM to 10:50:45 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
49. 10:54:35 PM [10:54:06 PM to 10:54:36 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
50. 10:56:33 PM [10:56:05 PM to 10:56:35 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
51. 11:00:28 PM [11:00:00 PM to 11:00:30 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
52. 11:02:27 PM [11:01:58 PM to 11:02:28 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
53. 11:06:25 PM [11:06:05 PM to 11:06:35 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
54. 11:12:24 PM [11:11:54 PM to 11:12:24 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
55. 11:12:35 PM [11:12:24 PM to 11:12:54 PM] score=20 hits=D60: D60 Moon: Aquarius -> Pisces
56. 11:14:25 PM [11:13:55 PM to 11:14:25 PM] score=20 hits=D60: D60 Asc: Taurus -> Gemini
57. 11:20:28 PM [11:20:27 PM to 11:20:57 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
58. 11:24:32 PM [11:24:31 PM to 11:25:01 PM] score=20 hits=D60: D60 Asc: Libra -> Scorpio
59. 11:26:34 PM [11:26:32 PM to 11:27:02 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
60. 11:30:40 PM [11:30:37 PM to 11:31:07 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
61. 11:32:43 PM [11:32:32 PM to 11:33:02 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
62. 11:36:51 PM [11:36:47 PM to 11:37:17 PM] score=20 hits=D60: D60 Asc: Aries -> Taurus
63. 11:43:04 PM [11:43:00 PM to 11:43:30 PM] score=20 hits=D60: D60 Asc: Cancer -> Leo
64. 11:45:10 PM [11:45:07 PM to 11:45:37 PM] score=20 hits=D60: D60 Asc: Leo -> Virgo
65. 11:51:27 PM [11:51:21 PM to 11:51:51 PM] score=20 hits=D60: D60 Asc: Scorpio -> Sagittarius
66. 11:55:40 PM [11:55:36 PM to 11:56:06 PM] score=20 hits=D60: D60 Asc: Capricorn -> Aquarius
67. 11:57:46 PM [11:57:40 PM to 11:58:10 PM] score=20 hits=D60: D60 Asc: Aquarius -> Pisces
68. 10:06:32 PM [10:06:07 PM to 10:06:37 PM] score=10 hits=D24: D24 Asc: Cancer -> Leo
69. 10:15:40 PM [10:15:15 PM to 10:15:45 PM] score=10 hits=D24: D24 Asc: Virgo -> Libra
70. 10:24:57 PM [10:24:31 PM to 10:25:01 PM] score=10 hits=D24: D24 Asc: Scorpio -> Sagittarius
71. 10:34:22 PM [10:33:55 PM to 10:34:25 PM] score=10 hits=D24: D24 Asc: Capricorn -> Aquarius
72. 10:43:55 PM [10:43:27 PM to 10:43:57 PM] score=10 hits=D24: D24 Asc: Pisces -> Aries
73. 10:53:36 PM [10:53:08 PM to 10:53:38 PM] score=10 hits=D24: D24 Asc: Taurus -> Gemini
74. 11:03:26 PM [11:02:57 PM to 11:03:27 PM] score=10 hits=D24: D24 Asc: Cancer -> Leo
75. 11:13:25 PM [11:13:05 PM to 11:13:35 PM] score=10 hits=D24: D24 Asc: Virgo -> Libra
76. 11:23:31 PM [11:23:30 PM to 11:24:00 PM] score=10 hits=D24: D24 Asc: Scorpio -> Sagittarius
77. 11:33:45 PM [11:33:43 PM to 11:34:13 PM] score=10 hits=D24: D24 Asc: Capricorn -> Aquarius
78. 11:44:07 PM [11:44:04 PM to 11:44:34 PM] score=10 hits=D24: D24 Asc: Pisces -> Aries
79. 11:54:36 PM [11:54:33 PM to 11:55:03 PM] score=10 hits=D24: D24 Asc: Taurus -> Gemini
