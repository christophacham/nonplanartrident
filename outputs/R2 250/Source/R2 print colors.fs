FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Edit the three values in 01 Colors - main and accent.
// Body selections keep each role attached when the bed moves.
function finishParts(context is Context, bodies is Query, rgb is array)
{
    if (isQueryEmpty(context, bodies))
        return;
    const finish = color(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255);
    setProperty(context, {"entities" : bodies,
                "propertyType" : PropertyType.APPEARANCE, "value" : finish});
}

annotation { "Feature Type Name" : "R2 print colors" }
export const printColors = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Main parts", "Filter" : EntityType.BODY && BodyType.SOLID }
        definition.primary is Query;
        annotation { "Name" : "Accent parts", "Filter" : EntityType.BODY && BodyType.SOLID }
        definition.secondary is Query;
        annotation { "Name" : "Fixed black hardware", "Filter" : EntityType.BODY && BodyType.SOLID }
        definition.fixedBlack is Query;
        annotation { "Name" : "Use main for all other solids", "Default" : false }
        definition.fullSet is boolean;
    }
    {
        const reverse = getVariable(context, "swapColors") == 1;
        const main = getVariable(context, "mainRGB");
        const accent = getVariable(context, "accentRGB");
        const base = definition.fullSet ? qBodyType(qEverything(EntityType.BODY), BodyType.SOLID) : definition.primary;
        const first = qSubtraction(base, qUnion([definition.secondary, definition.fixedBlack]));
        const second = qSubtraction(definition.secondary, definition.fixedBlack);
        finishParts(context, first, reverse ? accent : main);
        finishParts(context, second, reverse ? main : accent);
        finishParts(context, definition.fixedBlack, [38, 38, 38]);
    });
