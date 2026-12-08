# NeuroDataHub 기여 가이드

## 데이터셋 추가와 수정

`catalog.json`에서 데이터셋과 출처를 관리합니다. `id`는 고유하며, 기존 항목의 ID를 바꾸거나 재사용하지 않습니다.

- `name`: 원본 데이터셋 이름
- `modalities`: EEG, fMRI, ECG 등 신호 종류의 배열
- `category`, `description`: 한국어 연구 분야와 설명
- `url`: 공식 데이터셋 주소
- `access`, `license`: 출처로 확인한 접근 조건과 이용약관
- `scale`: 검증한 데이터 규모. 모르면 빈 문자열 유지
- `status`: 정보 검증 상태

같은 코호트의 하위 데이터셋이나 새 버전은 관계를 확인해 중복을 피합니다. 데이터셋 규모와 라이선스를 추정해서 채우지 않습니다. 일부 항목은 개별 릴리스가 아닌 데이터셋 계열입니다. Podcast ECoG의 정확한 등록번호와 링크는 확인 예정입니다.

## 모델 활용 이력

`usage`에 `dataset_id`, `model`, `role`, `source_url`을 기록합니다. `role`은 `Pre-training` 또는 `Downstream` 중 하나입니다. 논문 또는 공식 코드에서 해당 데이터셋의 역할을 확인한 경우에만 추가합니다.

## 화면 수정 및 로컬 확인

Python 3을 사용합니다. 별도의 패키지 설치는 필요하지 않습니다.

```sh
python scripts/validate_catalog.py
python rebuild.py
```

생성된 `index.html`을 브라우저에서 열어 검색, 필터, 상세 정보와 CSV 저장을 확인합니다. 화면과 동작은 `template.html`에서 수정합니다. `index.html`만 고치면 다음 빌드에서 덮어써집니다.

`catalog.json`, `template.html`과 재생성한 `index.html`을 함께 커밋하고 Pull Request를 열어주세요.

## 빌드와 배포

GitHub Actions는 Pull Request에서 데이터 검증과 사이트 빌드를 실행합니다. `main`에 반영되면 데이터를 HTML에 포함해 다시 빌드한 뒤 GitHub Pages에 배포합니다. 웹 배포물에는 사이트 파일만 포함됩니다.

처음 배포할 때는 저장소 Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 설정합니다. 이후 Actions의 **Deploy NeuroDataHub**에서 **Run workflow**로 다시 실행할 수 있습니다.

이 워크플로는 승인된 목록의 빌드와 배포를 자동화합니다. 외부 저장소에서 새 데이터셋을 주기적으로 수집하는 기능은 아직 포함하지 않습니다.
