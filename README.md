<img src="assets/hero.svg" alt="정덕환, Backend Developer. 커밋 328개를 실제 커밋한 시각에 점으로 찍은 하루 24시간의 하늘" width="100%">

<sub>점 하나가 commit 하나입니다. 가로는 commit한 시각, 위에서 아래로 갈수록 최근입니다.</sub>

### AI가 틀려도 멈추지 않는 서비스를 만드는 Backend Developer, 정덕환입니다.

경북대학교에서 글로벌소프트웨어융합을 전공하고, 카카오테크 캠퍼스 4기로 팀 서비스를 만들었습니다. Python과 FastAPI로 API를 만들고, LLM을 서비스에 붙이고, 배포까지 직접 합니다.

[Instagram](https://www.instagram.com/11.11_dh/) · [solved.ac](https://solved.ac/u/ghjnm1289) · [Projects](#projects) · [Side Project](#side-project) · [Tech Stack](#tech-stack) · [Stats](#stats)

<br>

## Experience

| When | What |
|:--|:--|
| **2026.12** | <img src="assets/icon-daejabo.png" alt="" width="20" align="top"> 학생총회 온라인 대자보, 경북대학교 자유발언 |
| **2026.11** | <img src="assets/icon-demoday.png" alt="" width="20" align="top"> 경북대학교 컴퓨터학부 해커톤, DemoDay |
| **2026.05 – 11** | <img src="assets/icon-anjeong.png" alt="" width="20" align="top"> 카카오테크 캠퍼스 4기, 안정형 |
| **2026.04 – 05** | <img src="assets/icon-aiya.png" alt="" width="20" align="top"> 종합설계프로젝트, AIYA |
| **2025.12** | 시스템프로그래밍 팀 프로젝트 Team Lead, MAZE TAG |
| **2025.11** | <img src="assets/icon-diary.png" alt="" width="20" align="top"> AI-conic 해커톤 **우수상**, 감정일기 |
| **2025** | <img src="assets/icon-photomoa.png" alt="" width="20" align="top"> SW교육원 창업해커톤 경진대회 **최우수상**, PhotoMoA |
| **2023.01 – 03** | [백준](https://github.com/1111-dh/baekjoon_python) 문제 풀이, [Unity Flappy Bird](https://github.com/1111-dh/Unity_flappybird) 클론 |
| **2022** | 경북대학교 컴퓨터학부 글로벌소프트웨어융합전공 입학 |

<br>

## Projects

<table>
<tr>
<td width="46%"><a href="https://1228daejabo-production.up.railway.app"><img src="assets/daejabo.jpg" alt="경북대학교 자유발언 첫 화면. 화면 속 글은 모두 예시" width="100%"></a></td>
<td width="54%">
<img src="assets/icon-daejabo.png" alt="" width="28" align="top">&nbsp; <b><a href="https://1228daejabo-production.up.railway.app">경북대학교 자유발언</a></b><br>
<sub>2026 학생총회 온라인 대자보, 2인 팀, Full-stack</sub><br><br>
학생총회에서 못다 한 말을 A4 대자보로 붙이고 읽는 사이트입니다. 학생 개인이 만든 비공식 사이트입니다.<br><br>
<sub>React, TypeScript, Java, Spring Boot, PostgreSQL</sub>
</td>
</tr>
</table>

- 휴대폰과 PC에서 줄바꿈까지 똑같은 A4 대자보 화면을 만들었습니다. 긴 글은 글자를 줄이지 않고 여러 장으로 나눕니다.
- 화면 그대로 이미지와 PDF로 저장합니다. 추가 라이브러리나 서버 전송 없이 브라우저에서 바로 만듭니다.
- 운영진이 글을 찾고, 공지를 띄우고, 방문자 수를 보는 Admin 화면과 API를 만들었습니다.

<sub>Typography & Animation courtesy of <a href="https://dhsh.in/">EdenGloria</a></sub>

<br>

<table>
<tr>
<td width="46%"><a href="https://github.com/1111-dh/DemoDay"><img src="assets/demoday.jpg" alt="DemoDay에서 저장소와 배포 주소를 입력하는 화면" width="100%"></a></td>
<td width="54%">
<img src="assets/icon-demoday.png" alt="" width="28" align="top">&nbsp; <b><a href="https://github.com/1111-dh/DemoDay">DemoDay</a></b><br>
<sub>2026 컴퓨터학부 해커톤, 3인 팀, Backend</sub><br><br>
GitHub repo와 배포 주소를 넣으면 실제 화면을 녹화해 발표용 데모 영상을 만듭니다. <a href="https://demoday-topaz.vercel.app/">Live Demo</a><br><br>
<sub>Python, FastAPI, Claude API</sub>
</td>
</tr>
</table>

- Repo의 코드에서 화면과 버튼을 찾아 촬영 시나리오를 만들고, LLM이 지어낸 경로는 걸러냅니다. [#1](https://github.com/1111-dh/DemoDay/pull/1)
- 화면을 보고 다음에 누를 곳을 고르는 녹화 Agent를 만들었습니다. [#62](https://github.com/1111-dh/DemoDay/pull/62)
- 여러 화면을 이미지 한 장으로 묶어 읽게 해서, 다섯 화면을 읽는 시간을 85초에서 1.5초로 줄였습니다. [#41](https://github.com/1111-dh/DemoDay/pull/41)
- 촬영할 사이트가 응답하지 않아도 영상은 나오게 했습니다. [#19](https://github.com/1111-dh/DemoDay/pull/19)

<br>

<table>
<tr>
<td width="46%"><a href="https://github.com/kakaotechcampus-4/ktc4-kyungpook-4"><img src="assets/anjeong.jpg" alt="안정형 앱의 시작, 안내, 만기 캘린더 화면" width="100%"></a></td>
<td width="54%">
<img src="assets/icon-anjeong.png" alt="" width="28" align="top">&nbsp; <b><a href="https://github.com/kakaotechcampus-4/ktc4-kyungpook-4">안정형</a></b><br>
<sub>2026 카카오테크 캠퍼스 4기 팀 프로젝트, Backend</sub><br><br>
세후 이자를 기준으로 예금과 적금을 조합해 주는 자산관리 서비스입니다.<br><br>
<sub>Python, FastAPI, PostgreSQL, Redis, AWS</sub>
</td>
</tr>
</table>

- Google, Kakao 소셜 로그인을 만들었습니다. 토큰은 HttpOnly Cookie로만 주고받습니다. [#56](https://github.com/kakaotechcampus-4/ktc4-kyungpook-4/pull/56)
- 로그인 없이 쓰던 기록을 로그인하면 계정으로 옮기고, 남의 기록은 볼 수 없게 막았습니다. [#70](https://github.com/kakaotechcampus-4/ktc4-kyungpook-4/pull/70)
- 가입한 상품을 모아 보는 캘린더와 로드맵 API를 만들었습니다. [#65](https://github.com/kakaotechcampus-4/ktc4-kyungpook-4/pull/65) [#72](https://github.com/kakaotechcampus-4/ktc4-kyungpook-4/pull/72)
- Merge하면 팀 서버에 자동으로 배포되는 CD를 만들었습니다. SSH key를 저장하지 않고 OIDC와 SSM을 씁니다. [#34](https://github.com/kakaotechcampus-4/ktc4-kyungpook-4/pull/34)

<br>

<table>
<tr>
<td width="46%"><a href="https://github.com/1111-dh/MAZETAG"><img src="assets/mazetag.jpg" alt="터미널에서 실행한 MAZE TAG 시작 화면" width="100%"></a></td>
<td width="54%">
<b><a href="https://github.com/1111-dh/MAZETAG">MAZE TAG</a></b><br>
<sub>2025 시스템프로그래밍 수업 팀 프로젝트, 3인 팀, Team Lead</sub><br><br>
백신과 바이러스로 나뉘어 쫓고 도망치는 터미널 미로 술래잡기입니다.<br><br>
<sub>C, ncurses, POSIX Threads, UDP</sub>
</td>
</tr>
</table>

- 팀장으로 기술 방향을 정하고 전체 시스템을 하나로 합쳤습니다.
- 중앙 서버 없이 UDP 멀티캐스트로 같은 네트워크에 있는 사람들과 바로 플레이합니다.
- 미로는 매 판 DFS로 새로 만들고, 플레이어 주변만 보이게 시야를 제한했습니다.

<br>

<img src="assets/icon-diary.png" alt="" width="28" align="top">&nbsp; **[감정일기](https://github.com/Y-Jimin/AIconicHackthone_MindMirror)** · 2025 AI-conic 해커톤 **우수상**, 2인 팀, Frontend & Design · [Demo Video](https://youtube.com/shorts/vl-CTuPZnME)

- 직접 쓰거나 AI 챗봇과 대화하면서 하루를 기록하는 앱입니다. React Native로 만들었습니다.
- 캘린더와 일기 작성, AI가 분석한 감정을 보여주는 리포트 화면을 만들었습니다.
- 기획과 디자인을 총괄했습니다.

<img src="assets/icon-photomoa.png" alt="" width="28" align="top">&nbsp; **PhotoMoA** · 2025 SW교육원 창업해커톤 경진대회 **최우수상**, Frontend & UI Design

- 사진을 책처럼 넘겨 보는 모바일 앨범입니다. React Native로 만들었습니다.
- 큰 이미지가 많아도 버벅이지 않게 렌더링을 최적화했습니다.
- 서비스 전체의 디자인 시스템을 만들었습니다.

<img src="assets/icon-aiya.png" alt="" width="28" align="top">&nbsp; **[AIYA](https://github.com/JongProject4/BE)** · 2026 종합설계프로젝트, Backend

- 소아과 AI 상담 서비스의 Chat API를 Java, Spring Boot, Gemini로 만들었습니다. [#16](https://github.com/JongProject4/BE/pull/16)
- 상담이 끝나면 내용을 분석해 종류와 위험도를 나눕니다. [#41](https://github.com/JongProject4/BE/pull/41)
- 아이의 알레르기와 병력을 상담에 반영했습니다. [#76](https://github.com/JongProject4/BE/pull/76)

<br>

## Side Project

<table>
<tr>
<td width="46%"><a href="https://github.com/1111-dh/Pokemon-champions-AI"><img src="assets/pokemon.jpg" alt="포켓몬 배틀을 턴별 승률 그래프로 복기하는 화면" width="100%"></a></td>
<td width="54%">
<img src="assets/icon-pokemon.png" alt="" width="28" align="top">&nbsp; <b><a href="https://github.com/1111-dh/Pokemon-champions-AI">Pokemon Champions AI</a></b><br>
<sub>2026 개인 프로젝트</sub><br><br>
포켓몬 챔피언스에서 내보낼 포켓몬과 기술을 추천하고, 끝난 배틀을 승률로 복기합니다.<br><br>
<sub>Python, TypeScript, Pokémon Showdown</sub>
</td>
</tr>
</table>

- 상대 여섯 마리를 보고 내보낼 세 마리와 선봉을 20초 안에 확률로 추천합니다. [#19](https://github.com/1111-dh/Pokemon-champions-AI/pull/19)
- 상대가 쓴 기술과 데미지로 숨은 도구를 추정합니다. 100판을 돌려 보니 실제 도구에 준 확률이 0.45에서 0.78로 올랐습니다. [#22](https://github.com/1111-dh/Pokemon-champions-AI/pull/22)
- 턴마다 승률을 다시 계산해서 실수였는지 운이었는지 나눠 보여줍니다. [#24](https://github.com/1111-dh/Pokemon-champions-AI/pull/24)

<br>

## Tech Stack

| Icons | Tools |
|:--|:--|
| <img src="assets/stack-lang.svg" alt="" height="36"> | **Languages**<br>Python, Java, C, TypeScript, JavaScript |
| <img src="assets/stack-back.svg" alt="" height="36"> | **Backend**<br>FastAPI, Spring Boot |
| <img src="assets/stack-data.svg" alt="" height="36"> | **Database**<br>PostgreSQL, MySQL, Redis |
| <img src="assets/stack-ops.svg" alt="" height="36"> | **DevOps**<br>AWS, Docker, GitHub Actions |
| <img src="assets/stack-front.svg" alt="" height="36"> | **Frontend**<br>React Native, Next.js |
| <img src="assets/stack-etc.svg" alt="" height="36"> | **Etc.**<br>Unity, Git, GitHub |

<br>

## Stats

<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
<img src="assets/stats-light.svg" alt="최근 1년 GitHub 기여 수, 활동한 날, merge된 PR, 공개 저장소, 월별 기여 수와 언어 비율" width="100%">
</picture>

<sub>최근 1년 기준이고 매주 자동으로 갱신됩니다. Merged PRs와 Public repos는 전체 기간이며, Languages에서 Unity 저장소는 뺐습니다.</sub>

<a href="https://solved.ac/u/ghjnm1289"><img src="https://mazassumnida.wtf/api/v2/generate_badge?boj=ghjnm1289" alt="solved.ac ghjnm1289 프로필" width="350"></a>
