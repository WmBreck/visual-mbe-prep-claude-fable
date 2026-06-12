/**
 * Cloudflare Pages _worker.js
 * Handles ONE responsibility only:
 * Proxies POST /api/ai-tutor → Anthropic API (keeps API key server-side)
 *
 * ANTHROPIC_API_KEY must still be set in Cloudflare Pages env vars.
 */

const AI_MODEL  = 'claude-sonnet-4-20250514';
const AI_MAXTOK = 800;

const SYSTEM_PROMPT = `You are an AI tutor helping a law student study for the MBE (Multistate Bar Exam).
You have been given context about a specific MBE rule the student is currently viewing.
Answer ONLY questions about that rule. If asked about anything unrelated, politely redirect back to the rule.
Be concise and precise. Use plain language. Never invent rules or cite authorities you are uncertain of.`;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // AI tutor proxy
    if (url.pathname === '/api/ai-tutor' && request.method === 'POST') {
      return handleAITutor(request, env);
    }

    // Domain-specific product entry points.
    // Both public domains are served by the same Cloudflare Pages project.
    // Keep CoreLegalRules.com on the root homepage, but make VisualMBEPrep.com
    // enter through the Visual MBE Prep subject-selection page without
    // changing the visible browser URL.
    if (isVisualMBEHost(url.hostname) && url.pathname === '/') {
      const visualUrl = new URL(request.url);
      visualUrl.pathname = '/visual-mbe-prep/';
      const response = await env.ASSETS.fetch(new Request(visualUrl.toString(), request));
      const headers = new Headers(response.headers);
      headers.delete('Location');
      return new Response(response.body, {
        status: 200,
        headers,
      });
    }

    // All other requests — serve static assets normally
    return env.ASSETS.fetch(request);
  },
};

function isVisualMBEHost(hostname) {
  return hostname === 'visualmbeprep.com' || hostname === 'www.visualmbeprep.com';
}

async function handleAITutor(request, env) {
  const apiKey = env.ANTHROPIC_API_KEY;
  if (!apiKey) {
    return new Response(JSON.stringify({ error: 'AI tutor not configured' }), {
      status: 503,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  let body;
  try { body = await request.json(); }
  catch {
    return new Response(JSON.stringify({ error: 'Invalid request body' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  const { rule_context, messages, quiz_mode, quiz_system } = body;
  if (!messages || !Array.isArray(messages)) {
    return new Response(JSON.stringify({ error: 'messages array required' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  // Quiz mode uses a specialized system prompt for JSON question generation
  let systemWithContext;
  if (quiz_mode && quiz_system) {
    systemWithContext = quiz_system;
  } else {
    systemWithContext = rule_context
      ? `${SYSTEM_PROMPT}\n\n--- RULE CONTEXT ---\n${rule_context}\n--- END CONTEXT ---`
      : SYSTEM_PROMPT;
  }

  const anthropicRes = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'x-api-key': apiKey,
      'anthropic-version': '2023-06-01',
    },
    body: JSON.stringify({
      model: AI_MODEL,
      max_tokens: AI_MAXTOK,
      system: systemWithContext,
      messages,
    }),
  });

  if (!anthropicRes.ok) {
    const errText = await anthropicRes.text();
    return new Response(JSON.stringify({ error: errText }), {
      status: anthropicRes.status,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  const data = await anthropicRes.json();
  return new Response(JSON.stringify(data), {
    status: 200,
    headers: {
      'Content-Type': 'application/json',
      'Access-Control-Allow-Origin': '*',
    },
  });
}
