using HomeBaseline.MaintenanceTui.Application;
using HomeBaseline.MaintenanceTui.Contracts;
using HomeBaseline.MaintenanceTui.Infrastructure;
using HomeBaseline.MaintenanceTui.Presentation;
using HomeBaseline.MaintenanceTui.Tests.Contracts;
using Spectre.Console.Testing;

namespace HomeBaseline.MaintenanceTui.Tests.Integration;

[TestClass]
public sealed class Feature004FlowTests
{
    [TestMethod]
    [DataRow("2\n\n\n\n", "CheckOnly")]
    [DataRow("99\n", null)]
    [DataRow("", null)]
    [DataRow("3\n\n\n\n\ny\n", "Update")]
    [DataRow("3\n\n\n\n\n\n", null)]
    [DataRow("3\n\n\n3\n\ny\ny\n", "Deep")]
    [DataRow("3\n\n\n3\n\n\ny\n", null)]
    [DataRow("3\n\n\n3\n\ny\n\n", null)]
    public void PlainModeAndConfirmation(string input, string? expected)
    {
        using var keys = new StringReader(input);
        using var output = new StringWriter();
        VerifyChoice(new PlainMaintenancePrompt(keys, output).ReadSelection(null), expected);
    }

    [TestMethod]
    [DataRow(false, true, true, "Update")]
    [DataRow(false, false, false, null)]
    [DataRow(true, true, true, "Deep")]
    [DataRow(true, false, true, null)]
    [DataRow(true, true, false, null)]
    public void EnhancedKeyboardConfirmation(bool deep, bool allowDeep, bool accept, string? expected)
    {
        var console = new TestConsole().Interactive();
        void ChooseThird()
        {
            console.Input.PushKey(ConsoleKey.DownArrow);
            console.Input.PushKey(ConsoleKey.DownArrow);
        }
        void Answer(bool yes = false) => console.Input.PushTextWithEnter(yes ? "y" : "");
        ChooseThird();
        console.Input.PushKey(ConsoleKey.Enter);
        Answer();
        Answer();
        if (deep) ChooseThird();
        console.Input.PushKey(ConsoleKey.Enter);
        Answer();
        if (deep) Answer(allowDeep);
        Answer(accept);
        VerifyChoice(new EnhancedMaintenancePrompt(console).ReadSelection(null), expected);
    }

    private static void VerifyChoice(MaintenanceSelection? selection, string? expected)
    {
        if (expected is null)
        {
            Assert.IsNull(selection);
            return;
        }
        Assert.IsNotNull(selection);
        Assert.IsTrue(MaintenanceSelectionValidator.Validate(selection).IsValid);
        Assert.AreEqual(expected == "CheckOnly" ? MaintenanceMode.CheckOnly : MaintenanceMode.Update,
            selection.Mode);
        Assert.AreEqual(expected == "Deep", selection.ConfirmDeepCleanup);
        Assert.AreEqual(expected == "Deep", selection.CleanupProfile == StorageCleanupProfile.Deep);
    }

    [TestMethod]
    [DataRow(true)]
    [DataRow(false)]
    public void LiveStatus(bool valid)
    {
        var run = Guid.NewGuid();
        var reader = new MaintenanceEventReader(run);
        var first = MaintenanceEventTests.EventJson(run, 1);
        var second = MaintenanceEventTests.EventJson(valid ? run : Guid.NewGuid(), 2, "phase-started");
        var events = reader.Feed(first + "\n" + second + "\n");
        Assert.AreEqual(valid ? 2 : 1, events.Count);
        Assert.AreEqual(!valid, reader.State.PresentationMode == EventPresentationMode.Degraded);
        var terminal = new TestConsole().Interactive();
        var now = DateTimeOffset.UnixEpoch;
        var view = new LiveMaintenanceView(() => now);
        foreach (var item in events)
        {
            Assert.IsTrue(view.RenderEvent(terminal, item));
            now += LiveMaintenanceView.MinimumRefreshInterval;
        }
        StringAssert.Contains(terminal.Output, "Maintenance started.");
        Assert.AreEqual(valid, terminal.Output.Contains("fleet"));
    }

    [TestMethod]
    [DataRow(0, "PASSED")]
    [DataRow(2, "RESULT_MISMATCH")]
    public void ResultReconciliation(int exit, string expected)
    {
        var id = Guid.NewGuid();
        var path = Path.GetFullPath("fixture.json");
        var report = new AtomicRunReport(path, id, true, "PASSED", 0, "fixture.log");
        var json = MaintenanceEventTests.EventJson(id, 1, "run-completed", "PASSED",
            new { reportPath = path, exitCode = 0, overallStatus = "PASSED" });
        var completion = new MaintenanceEventReader(id).Feed(json + "\n").Single();
        var result = new RunResultReconciler().Reconcile(id, exit, report, completion);
        Assert.AreEqual(expected, result.DisplayStatus);
        Assert.AreEqual(exit, result.ProcessExitCode);
    }

    [TestMethod]
    [DataRow(false)]
    [DataRow(true)]
    public async Task CancellationWaitsForChildWithoutRetry(bool repeat)
    {
        using var controller = new InterruptController();
        var dir = Directory.CreateTempSubdirectory();
        try
        {
            var marker = Path.Combine(dir.FullName, "started");
            var windows = OperatingSystem.IsWindows();
            var invocation = new ProcessInvocation(windows ? "pwsh" : "/bin/sh",
                windows
                    ? ["-NoProfile", "-NonInteractive", "-Command",
                       "Add-Content -LiteralPath '" + marker.Replace("'", "''") +
                       "' -Value start; Start-Sleep -Milliseconds 250; exit 0"]
                    : ["-c", "echo start >> \"$1\"; sleep 0.25", "fixture", marker],
                "fixture", Path.Combine(dir.FullName, "events"), Path.Combine(dir.FullName, "report"),
                Guid.NewGuid());
            var task = new MaintenanceProcessRunner().RunAsync(invocation, controller.Token);
            Assert.IsTrue(controller.RequestInterrupt());
            if (repeat) Assert.IsFalse(controller.RequestInterrupt());
            var result = await task.WaitAsync(TimeSpan.FromSeconds(30));
            Assert.AreEqual(130, result.ExitCode);
            CollectionAssert.AreEqual(new[] { "start" }, File.ReadAllLines(marker));
        }
        finally
        {
            dir.Delete(true);
        }
    }

    [TestMethod]
    [DataRow(false, InvocationRoute.Plain)]
    [DataRow(true, InvocationRoute.Enhanced)]
    public void PlainFallback(bool interactive, InvocationRoute expected)
    {
        var context = TerminalContext.Capture(UiMode.Enhanced, ".", []) with
        {
            StandardInputInteractive = true,
            StandardOutputInteractive = true,
            TerminalCapabilities = new TerminalCapabilities(true, interactive, 80),
        };
        Assert.AreEqual(expected, InvocationRouter.Route(context).Route);
        var launched = context with { ExistingArguments = ["--dry-run"] };
        Assert.AreEqual(InvocationRoute.Headless, InvocationRouter.Route(launched).Route);
    }
}
