export const render = () => `
<div class="family-evidence">
  <div class="family-evidence-control" hidden>
    <label>Experiment cohort
      <select aria-label="Experiment cohort">
        <option value="all">All cohorts</option>
        <option value="mnist">MNIST activation-space</option>
        <option value="pilot">Sensor-control pilot</option>
        <option value="cifar">Learned-credit CIFAR-10</option>
      </select>
    </label>
  </div>
  <section class="family-cohort" data-cohort="mnist" aria-labelledby="family-mnist">
    <h3 id="family-mnist">Activation-space on MNIST</h3>
    <p>784 → 1024 → 10 · 1 seed · 8 epochs · best test accuracy</p>
    <table><thead><tr><th scope="col">Method</th><th scope="col">Accuracy</th><th scope="col">Recorded time</th></tr></thead><tbody>
      <tr><th scope="row">AdamW</th><td><meter aria-hidden="true" min="0" max="100" value="97.80"></meter> 97.80%</td><td>29.5 s</td></tr>
      <tr><th scope="row">Activation-Space · hybrid head</th><td><meter aria-hidden="true" min="0" max="100" value="97.21"></meter> 97.21%</td><td>205.6 s</td></tr>
      <tr><th scope="row">Activation-Space · full probes</th><td><meter aria-hidden="true" min="0" max="100" value="96.87"></meter> 96.87%</td><td>180.1 s</td></tr>
    </tbody></table>
  </section>
  <section class="family-cohort" data-cohort="pilot" aria-labelledby="family-pilot">
    <h3 id="family-pilot">Short sensor-control pilot</h3>
    <p>390 steps · 2 seeds · held-out training validation · mean accuracy</p>
    <table><thead><tr><th scope="col">Method</th><th scope="col">Accuracy</th></tr></thead><tbody>
      <tr><th scope="row">Two-Timescale Activation-Space</th><td><meter aria-hidden="true" min="0" max="100" value="29.70"></meter> 29.70%</td></tr>
      <tr><th scope="row">Matched-JVP Control</th><td><meter aria-hidden="true" min="0" max="100" value="28.75"></meter> 28.75%</td></tr>
      <tr><th scope="row">Learned Credit-Map Hybrid</th><td><meter aria-hidden="true" min="0" max="100" value="44.14"></meter> 44.14%</td></tr>
      <tr><th scope="row">AdamW</th><td><meter aria-hidden="true" min="0" max="100" value="42.61"></meter> 42.61%</td></tr>
    </tbody></table>
  </section>
  <section class="family-cohort" data-cohort="cifar" aria-labelledby="family-cifar">
    <h3 id="family-cifar">Learned-credit hybrid on CIFAR-10</h3>
    <p>W512 / d7 residual MLP · 3 paired seeds · 50 epochs · mean accuracy</p>
    <table><thead><tr><th scope="col">Method</th><th scope="col">Accuracy</th></tr></thead><tbody>
      <tr><th scope="row">Learned Credit-Map Hybrid</th><td><meter aria-hidden="true" min="0" max="100" value="57.79"></meter> 57.79%</td></tr>
      <tr><th scope="row">AdamW</th><td><meter aria-hidden="true" min="0" max="100" value="60.93"></meter> 60.93%</td></tr>
    </tbody></table>
  </section>
</div>`;

export const style = `
.family-evidence-control { margin-bottom: 1.5rem; }
.family-evidence-control label { display: grid; gap: .4rem; max-width: 20rem; font-size: .85rem; font-weight: 700; }
.family-evidence-control select { width: 100%; padding: .5rem; border: 1px solid var(--site-line); background: var(--site-bg); color: var(--site-ink); font: inherit; }
.family-cohort + .family-cohort { margin-top: 1.75rem; }
.family-cohort h3 { margin: 0 0 .25rem; font-size: 1.05rem; }
.family-cohort p { margin: 0 0 .65rem; color: var(--site-muted); font-size: .85rem; }
.family-cohort table { width: 100%; font-size: .85rem; }
.family-cohort th, .family-cohort td { padding: .5rem; vertical-align: middle; }
.family-cohort meter { display: block; width: 100%; min-width: 4rem; height: .65rem; accent-color: var(--site-data-positive); }
.family-cohort[hidden] { display: none; }
`;

export const script = `
document.querySelectorAll('.family-evidence').forEach(function(root) {
  var contents = document.querySelector('.article-toc .table-of-contents');
  if (contents && !contents.closest('details.article-toc')) {
    var list = contents.querySelector('ul');
    var label = contents.querySelector('.menu-label');
    if (list && label) {
      var details = document.createElement('details');
      var summary = document.createElement('summary');
      summary.textContent = label.textContent;
      details.open = matchMedia('(min-width: 701px)').matches;
      details.append(summary, list);
      label.replaceWith(details);
    }
  }
  var control = root.querySelector('.family-evidence-control');
  var select = control.querySelector('select');
  var cohorts = root.querySelectorAll('.family-cohort');
  select.addEventListener('change', function() {
    cohorts.forEach(function(cohort) {
      cohort.hidden = select.value !== 'all' && cohort.dataset.cohort !== select.value;
    });
  });
  control.hidden = false;
});
`;