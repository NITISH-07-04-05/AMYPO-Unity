using UnityEditor;

public class BuildAPK
{
    public static void BuildAndroid()
    {
        string[] scenes = { "Assets/Scenes/ARTemplateScene.unity" };

        BuildPipeline.BuildPlayer(
            scenes,
            "Build/ARApp.apk",
            BuildTarget.Android,
            BuildOptions.None
        );
    }
}