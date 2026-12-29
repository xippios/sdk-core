- Conventions §10 give each job of the live workflow its right, as sdk-template renders the file
  from its 0.5.1 on: `live`, with the tests, holds `contents: read`, and `restart`, which reads no
  secret and starts the workflow anew after a runner that the upstream's gateway refused, alone
  holds `actions: write`. The sentence counts no jobs, so the one job `live` of an earlier tag of
  the template meets it too. The key still reaches the pytest step of `live` alone, and no pull
  request starts the workflow. (ADR-0032, §10, https://github.com/xippios/sdk-core/issues/763,
  https://github.com/xippios/sdk-template/issues/378)
