const { Octokit } = require("octokit");
const { createClient } = require("@supabase/supabase-js");
const fs = require("fs");

const octokit = new Octokit({ auth: process.env.GITHUB_TOKEN });
const supabase = createClient(process.env.SUPABASE_URL, process.env.SUPABASE_KEY);

async function syncCodexChanges() {
  try {
    // Fetch recent "proposed" or "in_progress" entries from project_change_log
    const { data: changes, error } = await supabase
      .from("project_change_log")
      .select("*")
      .in("status", ["proposed", "in_progress"])
      .eq("implemented_by", "Codex")
      .order("created_at", { ascending: false })
      .limit(10);

    if (error) throw error;

    for (const change of changes) {
      console.log(`Processing change: ${change.change_title}`);

      // Example: If files_changed is set, pull them from Codex and stage them
      if (change.files_changed && change.files_changed.length > 0) {
        // This is a placeholder—you'd integrate with the Codex Cloud API here
        console.log(`Files to sync: ${JSON.stringify(change.files_changed)}`);
        
        // Update status to "in_progress"
        await supabase
          .from("project_change_log")
          .update({ status: "in_progress", updated_at: new Date().toISOString() })
          .eq("id", change.id);
      }
    }

    console.log("Sync complete");
  } catch (err) {
    console.error("Sync failed:", err);
    process.exit(1);
  }
}

syncCodexChanges();