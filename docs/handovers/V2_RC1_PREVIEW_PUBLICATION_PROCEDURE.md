# V2 RC1 preview publication procedure

The repository's current GitHub Pages configuration is **Deploy from a branch: `main` / `/`** and its custom domain is `www.symtechventures.com`. Directly selecting the release branch as the Pages source would replace the production root. Do not change it to `release/v2.0-rc1`.

The isolated candidate is committed under `/preview/`. `tools/prepare_v2_preview.py` rebuilds this directory from the release checkout. All copied HTML pages receive `noindex,nofollow,noarchive`, and the preview contains its own deny-all `robots.txt`. Relative navigation, assets, and viewer paths remain scoped under `/preview/`.

For Central-approved publication, first protect the GitHub Actions environment named `github-pages` with the required Central reviewers. Then Central may change Pages **Build and deployment → Source** to **GitHub Actions** and manually run **Publish isolated V2 preview** from `release/v2.0-rc1`. The workflow reads the current `main` root snapshot, overlays only the release branch's `preview/` subtree, and deploys the combined artifact. The root website therefore comes from `main`; no release-root files are substituted. Confirm the deployed root and `/preview/` before Central acceptance. This workflow is deliberately `workflow_dispatch` only and has not been run.

After acceptance or cancellation, Central can return Pages to **Deploy from a branch: `main` / `/`**, then disable/remove the preview workflow and preview tree in a separately authorised cleanup. No DNS change is required. Do not deploy or merge the release branch into `main` as part of this procedure.

The preview retains existing Paper Three and Four single WebP assets. Their source-resolution limitation is documented in the milestone report; no artwork was generated.
