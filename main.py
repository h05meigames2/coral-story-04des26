#!/usr/bin/env python3
"""Entry make.fun — u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Menulis satu cerita pendek orisinal (Bahasa Indonesia) ke /output/entry.txt.
Deterministik, stdlib-only, tanpa network, tanpa membaca file di luar repo.
"""

import os

STORY = (
    "Badai merobek malam di Tanjung Karang ketika lampu mercusuar padam. Laras menaiki tangga "
    "besi sambil memeluk lentera minyak — ayahnya, Darma, berdiri di ruang lampu dari kuningan, "
    "matanya yang buta menatap gelap. \"Ayah, pensiunlah. Kapal itu tidak akan melihat kita.\" "
    "Darma meraba dinding, menemukan tangga ke balkon luar, lalu bernyanyi. Lagu lama istrinya — "
    "lagu yang dulu dinyanyikan dari menara yang sama untuk memanggilnya pulang dari laut. Angin "
    "membawa suaranya menembus hujan dan debur ombak. Di bawah, kapten kapal menoleh ke arah suara itu, memutar "
    "kemudi mengikuti nada yang naik-turun seperti mercusuar yang berkedip. Kapal merapat ke dermaga, "
    "selamat. Laras menangis di pelukan ayahnya. \"Besok ayah pensiun,\" bisiknya. Darma "
    "tersenyum. \"Besok kau yang menyanyi.\" Pagi harinya, untuk pertama kali, Laras naik ke menara "
    "sendirian — dan dari balkon, suaranya yang gemetar memanggil kapal-kapal pulang."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
