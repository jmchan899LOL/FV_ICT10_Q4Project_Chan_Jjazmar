from pyscript import document

container = document.getElementById("cards")

# 🔥 FIRST SECTION
container.innerHTML += """
<div class='section-title'>Joint Campout</div>
"""

campout = [
    "https://cdn.discordapp.com/attachments/829290676096729118/1501430944538562700/image.png?ex=69fc0c08&is=69faba88&hm=443d102555b68d19a591051376bda3ff511a6d4e673493b56c410b8653385c7e&",
    "https://cdn.discordapp.com/attachments/829290676096729118/1501431572664942672/image.png?ex=69fc0c9e&is=69fabb1e&hm=8b17ae40cb2f0406af4ccbce684b29ef7160093179d4c03c403e43439b527cc2&",
    "https://cdn.discordapp.com/attachments/829290676096729118/1501431622627495936/image.png?ex=69fc0caa&is=69fabb2a&hm=ef97dc1e23662ae0c3c38e9f002a800dd519edfe8aa644bb24bd97154b421703&",
]

for img in campout:
    container.innerHTML += f"""
    <div class='card'>
        <img src='{img}'>
    </div>
    """

# 🔥 SECOND SECTION
container.innerHTML += """
<div class='section-title'>Filipino Speech Choir</div>
"""

speech = [
    "https://cdn.discordapp.com/attachments/829290676096729118/1501438548098809877/image.png?ex=69fc131d&is=69fac19d&hm=aff8a42222ddb8ed872a6a5e50728c2e759d4fe2a4efd5c7d482d688c70d5745&",
    "https://cdn.discordapp.com/attachments/829290676096729118/1501438605674156163/image.png?ex=69fc132a&is=69fac1aa&hm=2e6668ea162673b155bfce00b2a59f4608c31ffa64ca1e18c5bc83b72f55480a&",
    "https://cdn.discordapp.com/attachments/829290676096729118/1501438687370547260/image.png?ex=69fc133e&is=69fac1be&hm=bf11ff629979a849765e7f3a5d056ef13b68dbf499d0e4894f4c155429598167&",
]

for img in speech:
    container.innerHTML += f"""
    <div class='card'>
        <img src='{img}'>
    </div>
    """