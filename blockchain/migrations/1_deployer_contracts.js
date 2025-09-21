const mil=artifacts.require("Prime");
const mod=artifacts.require("modexpTest");
const Ven=artifacts.require("venum");
module.exports=function(deployer)
{
    deployer.deploy(mil);
    deployer.deploy(mod);
    deployer.deploy(Ven);
}
